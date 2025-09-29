# Repository Guidelines

## Project Structure & Module Organization
- `main.py` holds the entry-point agent that routes through the OpenAI Agents SDK and LM Studio proxy.
- `utils.py` contains shared helpers such as environment bootstrapping; extend this module before adding new top-level utilities.
- `pyproject.toml` and `uv.lock` define dependencies managed via `uv`; keep tooling changes synchronized in both files.
- `Makefile` centralizes developer tasks; add new workflow shortcuts here.
- Place future tests under `tests/` using mirrors of the module paths (e.g., `tests/test_main.py`).

## Build, Test, and Development Commands
- `make setup` – installs `uv` (if missing) and syncs dependencies.
- `make fmt` – formats code with Ruff.
- `make lint` – runs static lint checks (`ruff check .`).
- `make typecheck` – executes type analysis with `ty`.
- `make check` – convenience target that runs lint and typecheck together.
- `make run` – runs `python main.py`, automatically loading `.env` if present.

## Coding Style & Naming Conventions
- Follow Ruff’s opinionated formatting; avoid manual deviations after `make fmt`.
- Use snake_case for functions/variables, PascalCase for classes, and UPPER_CASE for constants.
- Keep modules lightweight; prefer extending existing files before creating new top-level scripts.
- Wrap long strings at ~100 characters for readability.

## Testing Guidelines
- Add pytest-based suites under `tests/`; name files `test_<module>.py` and use descriptive test function names (e.g., `test_agent_returns_greeting`).
- Run upcoming suites with `uv run pytest`; integrate into `make check` once tests exist.
- Target high-level behaviors (agent prompts, configuration fallbacks) and include regression cases for bug fixes.

## Commit & Pull Request Guidelines
- Use Conventional Commit prefixes (`feat:`, `fix:`, `chore:`, etc.) to clarify intent.
- Keep commits scoped to a single concern and include docs/Makefile updates when behavior changes.
- Pull requests should describe motivation, testing performed (`make check`, manual runs), and any follow-up tasks.
- Link issues or TODO references directly in the PR description and provide screenshots or logs for user-facing changes.

## Configuration Tips
- Store local credentials in `.env` (respected by `make run`); never commit secrets.
- When switching LM Studio hosts, set `OPENAI_BASE_URL`, `OPENAI_API_KEY`, and `OPENAI_DEFAULT_MODEL` before running the agent.
