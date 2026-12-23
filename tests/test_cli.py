import pytest

from web_info_extractor import PageInfo, WebInfoError, main


def test_main_prints_title_and_links(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr(
        "sys.argv",
        ["web-info-extractor", "https://example.com/"],
    )
    monkeypatch.setattr(
        "web_info_extractor.WebInfoExtractor.extract",
        lambda self, url: PageInfo(
            title="Example Page",
            links=[
                "https://example.com/docs",
                "https://example.com/about",
            ],
            link_count=2,
        ),
    )

    main()

    captured = capsys.readouterr()
    assert captured.out == (
        "Title: Example Page\n"
        "Links: 2\n"
        "- https://example.com/docs\n"
        "- https://example.com/about\n"
    )
    assert captured.err == ""


def test_main_prints_zero_links(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr(
        "sys.argv",
        ["web-info-extractor", "https://example.com/"],
    )
    monkeypatch.setattr(
        "web_info_extractor.WebInfoExtractor.extract",
        lambda self, url: PageInfo(title="", links=[], link_count=0),
    )

    main()

    captured = capsys.readouterr()
    assert captured.out == "Title: \nLinks: 0\n"
    assert captured.err == ""


def test_main_without_url_exits(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr("sys.argv", ["web-info-extractor"])

    with pytest.raises(SystemExit) as exc_info:
        main()

    assert exc_info.value.code == 1
    captured = capsys.readouterr()
    assert captured.err == "Usage: web-info-extractor <url>\n"


def test_main_handles_web_info_error(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr(
        "sys.argv",
        ["web-info-extractor", "https://example.com/"],
    )

    def raise_error(self, url: str) -> PageInfo:
        raise WebInfoError("boom")

    monkeypatch.setattr(
        "web_info_extractor.WebInfoExtractor.extract",
        raise_error,
    )

    with pytest.raises(SystemExit) as exc_info:
        main()

    assert exc_info.value.code == 1
    captured = capsys.readouterr()
    assert captured.err == "Error: boom\n"
