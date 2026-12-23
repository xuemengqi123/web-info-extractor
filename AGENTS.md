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

- `src/web_info_extractor/`
  - `parser.py`: `PageInfo` data structure and `parse_html()` function.
  - `extractor.py`: `WebInfoError` exception and `WebInfoExtractor` class.
  - `__init__.py`: public exports and `main()` command-line entry point.
- `tests/`
  - `test_parser.py`: tests for title and link parsing.
  - `test_extractor.py`: tests for HTTP fetching and error handling.
  - `test_cli.py`: tests for the command-line entry point.
- `pyproject.toml`: project metadata, dependencies, Ruff configuration, and pytest configuration.
- `.pre-commit-config.yaml`: Ruff lint and format hooks.

## Coding standards

- Use type hints for public functions and methods.
- Keep functions small, focused, and testable.
- Avoid network access in unit tests; use fakes, stubs, or mocks.
- Use meaningful names and clear docstrings for important functions.
- Keep line length at 88 characters and follow the configured Ruff rules.
- Do not add dependencies that are not needed for the feature.
- Do not commit secrets, tokens, virtual environments, or generated build artifacts.

## Testing and quality checks

- Run the tests with coverage:

  ```bash
  uv run pytest --cov=web_info_extractor --cov-branch --cov-report=term-missing
  ```

- The project must keep 100% statement coverage for `src/web_info_extractor` and at least 50% branch coverage. The current tests achieve 100% statement coverage and 100% branch coverage.
- Tests must not depend on real websites. Mock `requests.get` and use in-memory HTML strings.
- Run Ruff lint and format checks:

  ```bash
  uv run ruff check .
  uv run ruff format --check .
  ```

- Install the Git Hook and run all pre-commit checks:

  ```bash
  uv run pre-commit install
  uv run pre-commit run --all-files
  ```

- Before committing a change to parser or extractor behavior, update or add tests and rerun the coverage command.

## Agent behavior

- Read the relevant files before changing them.
- Make focused changes that match the requested task; do not modify unrelated files.
- Explain important design decisions and report commands and results.
- Preserve existing user work and avoid reverting changes unless asked.
- Run the relevant tests and quality checks after changes.
- Do not fabricate test results, command output, or repository history.
- Use `uv` for running Python commands and managing dependencies.
