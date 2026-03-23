#!/usr/bin/env python3
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE_URLS = {
    "feishu": "https://open.feishu.cn",
    "lark": "https://open.larksuite.com",
}


def post_json(url: str, payload: dict) -> dict:
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            body = response.read().decode("utf-8")
            return json.loads(body)
    except urllib.error.HTTPError as error:
        body = error.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {error.code}: {body}") from error
    except urllib.error.URLError as error:
        raise RuntimeError(f"Network error: {error}") from error


def env_or_value(explicit: str | None, env_name: str) -> str | None:
    return explicit if explicit else os.getenv(env_name)


def main() -> int:
    parser = argparse.ArgumentParser(description="Get or refresh a Feishu/Lark user_access_token.")
    parser.add_argument("--domain", choices=sorted(BASE_URLS.keys()), default="feishu")
    parser.add_argument("--app-id", default=None)
    parser.add_argument("--app-secret", default=None)
    parser.add_argument("--code", default=None, help="OAuth authorization code")
    parser.add_argument("--refresh-token", default=None)
    parser.add_argument("--mode", choices=["authorization_code", "refresh_token"], required=True)
    parser.add_argument("--print-curl", action="store_true", help="Print request summary before sending")
    args = parser.parse_args()

    app_id = env_or_value(args.app_id, "FEISHU_APP_ID")
    app_secret = env_or_value(args.app_secret, "FEISHU_APP_SECRET")
    code = env_or_value(args.code, "FEISHU_AUTH_CODE")
    refresh_token = env_or_value(args.refresh_token, "FEISHU_REFRESH_TOKEN")

    if not app_id or not app_secret:
        print("Missing app credentials. Provide --app-id/--app-secret or set FEISHU_APP_ID / FEISHU_APP_SECRET.", file=sys.stderr)
        return 2

    if args.mode == "authorization_code" and not code:
        print("Missing authorization code. Provide --code or set FEISHU_AUTH_CODE.", file=sys.stderr)
        return 2

    if args.mode == "refresh_token" and not refresh_token:
        print("Missing refresh token. Provide --refresh-token or set FEISHU_REFRESH_TOKEN.", file=sys.stderr)
        return 2

    url = BASE_URLS[args.domain] + "/open-apis/authen/v2/oauth/token"
    payload = {
        "grant_type": args.mode,
        "app_id": app_id,
        "app_secret": app_secret,
    }
    if args.mode == "authorization_code":
        payload["code"] = code
    else:
        payload["refresh_token"] = refresh_token

    if args.print_curl:
        safe_payload = dict(payload)
        for key in ["app_secret", "code", "refresh_token"]:
            if key in safe_payload:
                safe_payload[key] = "***"
        print(json.dumps({"url": url, "payload": safe_payload}, ensure_ascii=False, indent=2), file=sys.stderr)

    response = post_json(url, payload)
    print(json.dumps(response, ensure_ascii=False, indent=2))

    code_value = response.get("code")
    if code_value not in (0, "0", None):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
