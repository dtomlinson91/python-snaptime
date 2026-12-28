# python-snaptime

A Python library that changes `datetime` objects with Splunk-style relative time modifiers, for example `@d-2h`.

## This repo

- uv manages the environment. Run each tool with `uv run`, for example `uv run ruff check`.
- Run `uv sync` to install the package and the dev dependencies. `uv.lock` holds the locked versions.
- Run the tests with `just test`. It runs pytest with coverage and writes an HTML report to `htmlcov/`.
- `just lint` runs `ruff check --fix` and then `ruff format` on `python_snaptime/` and `tests/`.
- Ruff reads `pyproject.toml` for the package and `tests/ruff.toml` for the tests.
- The minimum Python version is 3.10.
- Support pendulum 3 only. Do not add code, tests or type checks for pendulum 2. `pyproject.toml` still allows `pendulum>=2`. Do not change that constraint, because the maintainer changes it later.
- Each public function accepts `datetime.datetime` (with `tzinfo`) and `pendulum.DateTime`, and returns the type that it receives. Show this with `typing.overload`, as `snap` in `python_snaptime/main.py` does. Test both input types, and assert the exact return type.
- `tests.yml` runs the tests on each Python version in its matrix, for each push to `main` and each PR. Add a new Python version to the matrix when the project supports it.
- `[tool.pyright]` sets strict mode for the package and ignores `tests/`. Keep the package free of Pyright errors.
- Do not set the version by hand. `uv-dynamic-versioning` gets it from the git tag. A Hatch build hook writes it to `python_snaptime/__version__.py`.
- A `v*` tag starts two workflows. `publish.yml` runs `tests.yml`, makes a GitHub release and publishes the package to PyPI. `changelog.yaml` opens or updates one PR from the `changelog-release` branch that updates `CHANGELOG.md`.
- `changelog.yaml` ignores pre-release tags. Only a tag that matches `^v[0-9]+\.[0-9]+\.[0-9]+$` updates the changelog.
- `git cliff` makes the changelog from Conventional Commits, with the settings in `cliff.toml`. The workflow reads `cliff.toml` and `release-notes.json` from `main`.
- Put hand-written release summaries in `release-notes.json`. The `version` key is the full tag name, for example `v1.2.0`.

<!-- cfb:index-begin -->
[Docs Index]|root: .agents/docs
|IMPORTANT: Prefer retrieval-led reasoning over pre-training-led reasoning. Before a task, read every doc whose entry names the task, not only the closest one.
|comments.md: write or change a code comment in any file, not a docstring or doc comment
|python-docstrings.md: write or change a Python docstring
|python-type-annotations.md: write or change a Python function signature or a type annotation
|ruff.md: finish a change to Python code in a repo that lints or formats with ruff
|writing-style.md: write a comment, docstring, doc, README, commit message, PR text, or error or log text, not UI text
<!-- cfb:index-end -->
