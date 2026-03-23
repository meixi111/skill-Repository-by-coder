#!/usr/bin/env python3
import argparse
import json
import re
import shutil
import zipfile
from pathlib import Path

CANDIDATE_ENCODINGS = ["utf-8", "utf-8-sig", "gb18030", "gbk", "utf-16", "latin-1"]


def read_text_best_effort(path: Path) -> tuple[str, str]:
    raw = path.read_bytes()
    best_text = None
    best_encoding = None
    best_score = None
    for encoding in CANDIDATE_ENCODINGS:
        try:
            text = raw.decode(encoding)
        except Exception:
            continue
        replacement_count = text.count("�")
        weird_count = text.count("��")
        score = replacement_count * 10 + weird_count
        if best_score is None or score < best_score:
            best_text = text
            best_encoding = encoding
            best_score = score
    if best_text is None:
        raise RuntimeError(f"Unable to decode {path}")
    return best_text, best_encoding or "unknown"


def normalize_markdown(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"^\*\*\*\s*\n", "", text)
    text = re.sub(r"<span[^>]*>(.*?)</span>", r"\1", text)
    text = text.replace("&#x20;", " ")
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Prepare a Cloud Document Converter export bundle for Feishu restore.")
    parser.add_argument("zip_path")
    parser.add_argument("--out-dir", required=True)
    args = parser.parse_args()

    zip_path = Path(args.zip_path)
    out_dir = Path(args.out_dir)
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(zip_path, "r") as archive:
        archive.extractall(out_dir)

    md_files = sorted(out_dir.rglob("*.md"))
    if not md_files:
        raise RuntimeError("No markdown file found in export bundle")

    primary_md = max(md_files, key=lambda item: item.stat().st_size)
    markdown_text, encoding = read_text_best_effort(primary_md)
    normalized = normalize_markdown(markdown_text)

    normalized_md = out_dir / "normalized.md"
    normalized_md.write_text(normalized, encoding="utf-8")

    image_files = sorted([p for p in out_dir.rglob("*") if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".gif"}])
    stable_images = []
    stable_dir = out_dir / "normalized-images"
    stable_dir.mkdir(exist_ok=True)
    for index, image in enumerate(image_files, start=1):
        target = stable_dir / f"img-{index}{image.suffix.lower()}"
        shutil.copy2(image, target)
        stable_images.append(str(target))

    image_refs = re.findall(r"!\[[^\]]*\]\(([^\)]+)\)", normalized)
    manifest = {
        "zip_path": str(zip_path),
        "primary_markdown": str(primary_md),
        "detected_encoding": encoding,
        "normalized_markdown": str(normalized_md),
        "image_reference_count": len(image_refs),
        "normalized_images": stable_images,
    }
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
