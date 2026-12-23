# AGENTS.md

## Project

`web-info-extractor` is a small Python project for the "Open Source Software Development and Technology" course. It reads a web page and extracts the page title, deduplicated absolute HTTP/HTTPS links, and the number of links.

## Main features

- Accept a web page URL as input.
- Fetch the page with `requests` and parse it with `beautifulsoup4`.
- Return the page title; if no `<title>` element exists, return an empty string.
- Extract `href` values from `<a>` elements, convert relative URLs to absolute URLs, keep only HTTP/HTTPS links, and deduplicate them in first-seen order.
- Handle pages with no valid links and HTTP request failures.
- Provide a simple command-line entry point.

## Development tools

- Python 3.12
- uv for project, Python version, and dependency management
- pytest and pytest-cov for tests
- Ruff for linting and formatting
- pre-commit for Git hooks
- Git and GitHub for version control

## Code organization

- `src/web_info_extractor/` contains the package.
  - `parser.py`: HTML parsing function and result data structure.
  - `extractor.py`: `WebInfoExtractor` class for HTTP fetching and extraction.
  - `__init__.py`: public exports and simple command-line entry point.
- `tests/` contains pytest tests.
- `pyproject.toml` contains project metadata and tool configuration.

## Coding standards

- Use type hints for public functions and methods.
- Keep functions small, focused, and testable.
- Avoid network access in unit tests; use fakes, stubs, or mocks.
- Use meaningful names and clear docstrings for important functions.
- Keep line length at 88 characters and follow the configured Ruff rules.
- Do not add dependencies that are not needed for the feature.
- Do not commit secrets, tokens, virtual environments, or generated build artifacts.

## Agent behavior

- Read the relevant files before changing them.
- Make focused changes that match the requested task; do not modify unrelated files.
- Explain important design decisions and report commands and results.
- Preserve existing user work and avoid reverting changes unless asked.
- Run the relevant tests and quality checks after changes.
- Do not fabricate test results, command output, or repository history.
- Use `uv` for running Python commands and managing dependencies.
