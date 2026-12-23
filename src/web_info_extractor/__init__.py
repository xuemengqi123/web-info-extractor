import sys

from .extractor import WebInfoError, WebInfoExtractor
from .parser import PageInfo, parse_html

__all__ = ["PageInfo", "WebInfoError", "WebInfoExtractor", "parse_html", "main"]


def main() -> None:
    """Run the command-line interface."""
    if len(sys.argv) < 2:
        print("Usage: web-info-extractor <url>", file=sys.stderr)
        raise SystemExit(1)

    url = sys.argv[1]
    try:
        info = WebInfoExtractor().extract(url)
    except WebInfoError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc

    print(f"Title: {info.title}")
    print(f"Links: {info.link_count}")
    for link in info.links:
        print(f"- {link}")
