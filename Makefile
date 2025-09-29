.DEFAULT_GOAL := help

UV ?= uv
ENV_FILE ?= .env
ENV_ARG := $(if $(wildcard $(ENV_FILE)),--env-file=$(ENV_FILE),)

UV_RUN = $(UV) run $(ENV_ARG)

.PHONY: help install-uv sync setup fmt lint lint-fix typecheck-ty typecheck check try run clean

help:
	@echo "Project targets:"
	@printf '  %-18s %s\n' \
	  "install-uv" "Install uv locally (one-time)." \
	  "sync" "Sync dependencies defined in pyproject.toml." \
	  "setup" "Install uv if needed and sync dependencies." \
	  "fmt" "Format code with ruff." \
	  "lint" "Run lint checks." \
	  "lint-fix" "Auto-fix lint issues." \
	  "typecheck" "Run type checks (ty)." \
	  "check" "Run lint and typecheck together." \
	  "run" "Execute main.py with optional env file." \
	  "demo-tools" "Run the tools demo script." \
	  "try" "Alias for run (kept for backwards compatibility)."

install-uv:
	curl -LsSf https://astral.sh/uv/install.sh | sh

sync:
	$(UV) sync

setup: install-uv sync

fmt:
	$(UV_RUN) ruff format

lint:
	$(UV_RUN) ruff check .

lint-fix:
	$(UV_RUN) ruff check . --fix

typecheck-ty:
	$(UV_RUN) ty check

typecheck: typecheck-ty

check: lint typecheck

run:
	$(UV_RUN) python main.py

try: run

demo-tools:
	$(UV_RUN) python demos/demo_tools.py

clean:
	$(UV) clean --all
