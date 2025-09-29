# Repository Guidelines

## Project Structure & Module Organization
- `main.py` is the runnable entry point; it configures the OpenAI Agents SDK, drives a single demo interaction, and exports `conversation_graph.png` for visualization.
- `utils.py` centralizes environment loading and LM Studio client configuration. Extend this module before adding new top-level helpers.
- `pyproject.toml` and `uv.lock` define dependencies managed via `uv`; update both when adding packages.
- `Makefile` encapsulates local workflows. Future tests should live under `tests/` (e.g., `tests/test_main.py`).

## Build, Test, and Development Commands
- `make setup` – installs `uv` if missing and synchronizes dependencies.
- `make fmt` – runs `ruff format` to enforce layout.
- `make lint` / `make lint-fix` – run `ruff check` (optionally with `--fix`).
- `make typecheck` – executes static analysis with `ty`.
- `make check` – chains linting and typechecking for pre-commit verification.
- `make run` – executes `python main.py`, loading `.env` automatically when present.
- `make clean` – clears `uv` artifacts for a fresh dependency install.

## Coding Style & Naming Conventions
- Use 4-space indentation and let Ruff manage formatting (`make fmt`).
- Prefer snake_case for functions and variables, PascalCase for classes, and CONSTANT_CASE for module-level constants.
- Keep modules focused; add new agents or utilities as functions within existing files unless the feature is substantial.

## Testing Guidelines
- Adopt `pytest` with files named `test_<module>.py`; mirror source module paths to keep intent clear.
- Group related assertions with descriptive test names (e.g., `test_agent_returns_greeting`).
- Run suites via `uv run pytest`; wire this command into the Makefile once tests are in place.

## Commit & Pull Request Guidelines
- Follow Conventional Commit prefixes (`feat:`, `fix:`, `chore:`, etc.) and keep commits logically scoped.
- Reference issues or TODOs in commit messages when applicable.
- Pull requests should summarize motivation, list verification steps (`make check`, `make run`), and attach screenshots or logs for user-visible changes.

## Configuration Tips
- Store secrets in `.env`; the Makefile automatically loads it when present.
- Required variables: `DEFAULT_MODEL` (model slug exposed by LM Studio). Optional overrides: `LMSTUDIO_BASE_URL` and `LMSTUDIO_API_KEY`.
- Restart shells or rerun `make run` after changing environment variables to ensure the agent uses updated settings.
