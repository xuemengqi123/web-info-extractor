from web_info_extractor import parse_html


def test_parse_html_extracts_title_and_unique_absolute_links() -> None:
    html = """
    <html>
      <head><title>Example Page</title></head>
      <body>
        <a href="/docs">Documentation</a>
        <a href="https://example.com/about">About</a>
        <a href="/docs">Documentation again</a>
        <a href="   ">Blank</a>
        <a href="mailto:test@example.com">Email</a>
        <a href="javascript:void(0)">Script</a>
      </body>
    </html>
    """

    info = parse_html(html, "https://example.com/")

    assert info.title == "Example Page"
    assert info.links == [
        "https://example.com/docs",
        "https://example.com/about",
    ]
    assert info.link_count == 2


def test_parse_html_returns_empty_values_for_missing_title_and_links() -> None:
    html = "<html><body><p>No links here.</p></body></html>"

    info = parse_html(html, "https://example.com/")

    assert info.title == ""
    assert info.links == []
    assert info.link_count == 0


def test_parse_html_returns_empty_title_for_blank_title() -> None:
    info = parse_html(
        "<html><head><title>   </title></head></html>",
        "https://example.com/",
    )

    assert info.title == ""
    assert info.links == []
    assert info.link_count == 0
