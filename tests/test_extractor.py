import pytest
import requests

from web_info_extractor import PageInfo, WebInfoError, WebInfoExtractor


class FakeResponse:
    def __init__(self, text: str) -> None:
        self.text = text

    def raise_for_status(self) -> None:
        return None


def test_extractor_fetches_html_and_parses(monkeypatch: pytest.MonkeyPatch) -> None:
    html = (
        "<html><head><title>Example</title></head>"
        "<body><a href='/docs'>Docs</a></body></html>"
    )
    calls: dict[str, object] = {}

    def fake_get(url: str, timeout: float) -> FakeResponse:
        calls["url"] = url
        calls["timeout"] = timeout
        return FakeResponse(html)

    monkeypatch.setattr("web_info_extractor.extractor.requests.get", fake_get)

    info = WebInfoExtractor(timeout=5).extract("https://example.com/")

    assert info == PageInfo(
        title="Example",
        links=["https://example.com/docs"],
        link_count=1,
    )
    assert calls == {"url": "https://example.com/", "timeout": 5}


def test_extractor_raises_web_info_error_on_request_failure(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fake_get(url: str, timeout: float) -> FakeResponse:
        raise requests.ConnectionError("connection failed")

    monkeypatch.setattr("web_info_extractor.extractor.requests.get", fake_get)

    with pytest.raises(WebInfoError, match="connection failed"):
        WebInfoExtractor().extract("https://example.com/")


def test_extractor_raises_web_info_error_on_http_error(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class ErrorResponse(FakeResponse):
        def raise_for_status(self) -> None:
            raise requests.HTTPError("404 Client Error")

    def fake_get(url: str, timeout: float) -> ErrorResponse:
        return ErrorResponse("<html></html>")

    monkeypatch.setattr("web_info_extractor.extractor.requests.get", fake_get)

    with pytest.raises(WebInfoError, match="404 Client Error"):
        WebInfoExtractor().extract("https://example.com/")
