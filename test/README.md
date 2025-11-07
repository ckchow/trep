# Running Tests

## Install test dependencies

```bash
uv pip install -e ".[test]"
```

## Run tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run with coverage
pytest --cov=trep --cov-report=html

# Run specific test file
pytest test/test_system.py

# Run specific test function
pytest test/test_system.py::test_system_init
```

## Using uv directly (without install)

```bash
# Run tests
uv run --with pytest pytest test/

# With coverage
uv run --with pytest --with pytest-cov pytest test/ --cov=trep
```
