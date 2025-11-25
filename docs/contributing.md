---
icon: lucide/git-branch
---

# Contributing

Contributions are welcome! This project adheres to a lightweight workflow
centered around tests, typing, and documentation.

## Environment setup

```bash
git clone https://github.com/butterlyn/claude-sandbox-rpn.git
cd claude-sandbox-rpn
uv sync --all-extras --dev
```

## Development loop

1. Write or update tests in `tests/` (there is a one-to-one mapping with `src/`)
   using fixtures, parameterization, and the ARRANGE–ACT–ASSERT format.
2. Implement the corresponding production changes in `src/rpn/`.
3. Run the full suite:

   ```bash
   uv run ruff check
   uv run pyright
   uv run pytest --cov
   ```

4. Refresh the docs when behaviour changes:

   ```bash
   uv run zensical build --clean
   ```

## Documentation

The Zensical configuration lives in `zensical.toml`, and Markdown sources are in
`docs/`. Preview documentation locally with `uv run zensical serve` before
opening a pull request.

## Releases

Publishing is automated via GitHub Actions:

- CI verifies `ruff`, `pyright`, `pytest`, and coverage on every push.
- Tagged releases trigger `uv publish` to push to PyPI.
- Documentation is deployed to GitHub Pages after every successful build.

Make sure the changelog (if applicable) and docs are up to date before tagging a
release.
