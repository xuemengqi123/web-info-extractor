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

## Development

Run tests with coverage:

```bash
uv run pytest --cov=web_info_extractor --cov-branch --cov-report=term-missing
```

Run Ruff checks:

```bash
uv run ruff check .
uv run ruff format --check .
```

Run pre-commit checks:

```bash
uv run pre-commit install
uv run pre-commit run --all-files
```

## Building the package

```bash
uv build
```

This creates a wheel and a source distribution in `dist/`.

## Docker

Build the image:

```bash
docker build -t web-info-extractor:0.1.0 .
```

Run the container. By default it executes the full pytest suite:

```bash
docker run --rm web-info-extractor:0.1.0
```

## Continuous integration

GitHub Actions runs the tests, Ruff checks, package build, artifact upload, and
Docker image build for pushes and pull requests targeting `main`.
