#!/usr/bin/env python3
import argparse
import json
import re
import shutil
import zipfile
from pathlib import Path

CANDIDATE_ENCODINGS = ["utf-8", "utf-8-sig", "gb18030", "gbk", "utf-16", "latin-1"]
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".gif"}


def text_quality_score(text: str) -> int:
    replacement = text.count("�")
    suspicious = len(re.findall(r"\?{2,}|�\?|\?�", text))
    broken_tags = text.count("<span") + text.count("</span>")
    return replacement * 20 + suspicious * 10 + broken_tags


def read_text_best_effort(path: Path) -> tuple[str, str, int]:
    raw = path.read_bytes()
    best = None
    for encoding in CANDIDATE_ENCODINGS:
        try:
            text = raw.decode(encoding)
        except Exception:
            continue
        score = text_quality_score(text)
        if best is None or score < best[2]:
            best = (text, encoding, score)
    if best is None:
        raise RuntimeError(f"Unable to decode {path}")
    return best


def normalize_markdown(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"^\*\*\*\s*\n", "", text)
    text = re.sub(r"<span[^>]*>(.*?)</span>", r"\1", text)
    text = text.replace("&#x20;", " ")
    text = text.replace("\u00a0", " ")
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def markdown_candidate_score(path: Path) -> tuple[int, int, int]:
    text, _, quality = read_text_best_effort(path)
    heading_count = len(re.findall(r"^#{1,6}\s", text, flags=re.M))
    image_refs = len(re.findall(r"!\[[^\]]*\]\(([^\)]+)\)", text))
    return (-heading_count, quality, -image_refs)


def choose_primary_markdown(md_files: list[Path]) -> Path:
    def key(path: Path):
        size_bias = -path.stat().st_size
        heading_bias, quality_bias, image_bias = markdown_candidate_score(path)
        return (heading_bias, quality_bias, image_bias, size_bias, path.name)
    return min(md_files, key=key)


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

    primary_md = choose_primary_markdown(md_files)
    markdown_text, encoding, quality = read_text_best_effort(primary_md)
    normalized = normalize_markdown(markdown_text)

    image_files = sorted(
        [path for path in out_dir.rglob("*") if path.is_file() and path.suffix.lower() in IMAGE_SUFFIXES],
        key=lambda item: item.name,
    )
    stable_dir = out_dir / "normalized-images"
    stable_dir.mkdir(exist_ok=True)

    stable_images = []
    image_name_map = {}
    for index, image in enumerate(image_files, start=1):
        stable_name = f"img-{index}{image.suffix.lower()}"
        target = stable_dir / stable_name
        shutil.copy2(image, target)
        stable_images.append(str(target))
        image_name_map[image.name] = stable_name

    image_refs = re.findall(r"!\[[^\]]*\]\(([^\)]+)\)", normalized)
    image_ref_map = []
    for ref in image_refs:
        ref_path = Path(ref)
        stable_name = image_name_map.get(ref_path.name)
        image_ref_map.append({"original_ref": ref, "stable_name": stable_name})
        if stable_name:
            normalized = normalized.replace(ref, f"normalized-images/{stable_name}")

    normalized_md = out_dir / "normalized.md"
    normalized_md.write_text(normalized, encoding="utf-8")

    manifest = {
        "zip_path": str(zip_path),
        "primary_markdown": str(primary_md),
        "detected_encoding": encoding,
        "quality_score": quality,
        "normalized_markdown": str(normalized_md),
        "image_reference_count": len(image_refs),
        "normalized_images": stable_images,
        "image_ref_map": image_ref_map,
    }
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
