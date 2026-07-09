import argparse
import json
import os
import sys
from typing import Any, Dict

import requests
from dotenv import load_dotenv

load_dotenv()

TISTORY_ACCESS_TOKEN = os.getenv("TISTORY_ACCESS_TOKEN")
TISTORY_BLOG_NAME = os.getenv("TISTORY_BLOG_NAME")
NAVER_ACCESS_TOKEN = os.getenv("NAVER_ACCESS_TOKEN")


def publish_to_tistory(title: str, content: str, category: int = 0, visibility: int = 0) -> Dict[str, Any]:
    if not TISTORY_ACCESS_TOKEN or not TISTORY_BLOG_NAME:
        raise RuntimeError("Set TISTORY_ACCESS_TOKEN and TISTORY_BLOG_NAME in your .env file")

    url = "https://www.tistory.com/apis/post/write"
    payload = {
        "access_token": TISTORY_ACCESS_TOKEN,
        "output": "json",
        "blogName": TISTORY_BLOG_NAME,
        "title": title,
        "content": content,
        "visibility": visibility,
        "category": category,
        "published": "Y",
    }

    response = requests.post(url, data=payload, timeout=20)
    response.raise_for_status()
    return response.json()


def publish_to_naver(title: str, content: str, category: str = "", publish: bool = True) -> Dict[str, Any]:
    if not NAVER_ACCESS_TOKEN:
        raise RuntimeError("Set NAVER_ACCESS_TOKEN in your .env file")

    url = "https://openapi.naver.com/v1/blog/posts"
    headers = {
        "Authorization": f"Bearer {NAVER_ACCESS_TOKEN}",
        "Content-Type": "application/json",
    }
    payload = {
        "title": title,
        "contents": content,
        "category": category,
        "publish": publish,
    }

    response = requests.post(url, headers=headers, data=json.dumps(payload), timeout=20)
    response.raise_for_status()
    return response.json()


def publish_all(title: str, content: str, target: str = "both") -> Dict[str, Any]:
    results: Dict[str, Any] = {}

    if target in {"both", "tistory"}:
        results["tistory"] = publish_to_tistory(title, content)

    if target in {"both", "naver"}:
        results["naver"] = publish_to_naver(title, content)

    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Publish a blog post to Tistory and/or Naver Blog")
    parser.add_argument("--title", required=True, help="Post title")
    parser.add_argument("--content", required=True, help="Post content")
    parser.add_argument(
        "--target",
        default="both",
        choices=["both", "tistory", "naver"],
        help="Which service to publish to",
    )
    args = parser.parse_args()

    try:
        result = publish_all(args.title, args.content, args.target)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as exc:
        print(f"Publishing failed: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
