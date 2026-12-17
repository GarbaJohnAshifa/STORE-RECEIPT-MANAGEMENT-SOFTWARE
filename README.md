# Store Receipt Management Software

## Running tests

The project requires Python 3.15 or newer. Install the project and its development
dependencies, including Pytest, with:

```bash
uv sync --group dev
```

Run the test suite from the repository root with:

```bash
uv run --group dev pytest
```

Pytest discovers test modules named `test_*.py` in the `tests/` directory.
