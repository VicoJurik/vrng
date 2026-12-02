# Contributing

Contributions are welcome.

## Development setup

1. Clone the repository.
2. Create a virtual environment:

   ```bash
   python3 -m venv .venv
   ```

3. Activate the environment:

   ```bash
   source .venv/bin/activate
   ```

4. Install development dependencies:

   ```bash
   pip install -e ".[dev]"
   ```

## Code quality

Before submitting a pull request, run:

```bash
ruff check .
ruff format --check .
pytest
```

## Pull requests

- Keep changes focused.
- Add tests for new behavior.
- Update documentation when necessary.
- Ensure all CI checks pass.
