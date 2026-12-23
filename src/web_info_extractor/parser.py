from dataclasses import dataclass
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup


@dataclass(frozen=True)
class PageInfo:
    """Information extracted from a web page."""

    title: str
    links: list[str]
    link_count: int


def parse_html(html: str, base_url: str) -> PageInfo:
    """Extract the title and unique HTTP/HTTPS links from HTML."""
    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.get_text(strip=True) if soup.title else ""
    links: list[str] = []
    seen: set[str] = set()

    for anchor in soup.find_all("a", href=True):
        href = anchor["href"].strip()
        if not href:
            continue

        absolute = urljoin(base_url, href)
        if urlparse(absolute).scheme.lower() not in {"http", "https"}:
            continue
        if absolute in seen:
            continue

        seen.add(absolute)
        links.append(absolute)

    return PageInfo(title=title, links=links, link_count=len(links))
