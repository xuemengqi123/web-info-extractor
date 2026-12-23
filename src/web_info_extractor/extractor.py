import requests

from .parser import PageInfo, parse_html


class WebInfoError(Exception):
    """Raised when a web page cannot be fetched."""


class WebInfoExtractor:
    """Fetch a web page and extract its title and links."""

    def __init__(self, timeout: float = 10.0) -> None:
        self.timeout = timeout

    def fetch_html(self, url: str) -> str:
        """Fetch the HTML content of a URL."""
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
        except requests.RequestException as exc:
            raise WebInfoError(f"Failed to fetch {url}: {exc}") from exc

        return response.text

    def extract(self, url: str) -> PageInfo:
        """Fetch a URL and extract its title and links."""
        return parse_html(self.fetch_html(url), url)
