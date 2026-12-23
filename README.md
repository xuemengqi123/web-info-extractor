# web-info-extractor

A simple Python tool that reads a web page and extracts:

- the page title;
- the absolute HTTP/HTTPS links on the page, in first-seen order without duplicates;
- the number of unique links.

## Requirements

- Python 3.12 or newer
- uv

## Setup

```bash
uv sync
```

## Usage

```bash
uv run web-info-extractor https://example.com/
```

Example output:

```text
Title: Example Page
Links: 2
- https://example.com/docs
- https://example.com/about
```

If the page has no `<title>` element, the tool prints an empty title. If the
request fails, it prints an error message and exits with a non-zero status.
