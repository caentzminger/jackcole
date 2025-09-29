from __future__ import annotations

import os

from agents import (
    set_default_openai_api,
    set_default_openai_client,
)
from dotenv import load_dotenv
from openai import AsyncOpenAI
from rich.console import Console

console = Console()


def load_env_vars() -> None:
    """Load environment variables from the project's `.env` file.

    The helper mirrors `dotenv.load_dotenv()` so contributors can import a
    single function to populate configuration before interacting with the
    agent.

    Returns:
        None: Environment variables are loaded for their side effects.
    """
    load_dotenv()


def configure_lm_studio_client() -> None:
    """Register LM Studio as the default OpenAI-compatible backend.

    This helper ensures environment variables are loaded and configures the
    Agents SDK with an `AsyncOpenAI` client pointing to the LM Studio REST
    gateway. The client uses:

    * `LMSTUDIO_BASE_URL` – overrides the default `http://localhost:1234/api/v0`.
    * `LMSTUDIO_API_KEY` – custom authorization header (defaults to "lm-studio").

    Returns:
        None: The global OpenAI client is updated for the current process.
    """
    load_env_vars()

    base_url = os.environ.get("LMSTUDIO_BASE_URL") or "http://localhost:1234/api/v0"
    api_key = os.environ.get("LMSTUDIO_API_KEY") or "lm-studio"

    set_default_openai_client(AsyncOpenAI(base_url=base_url, api_key=api_key))
    set_default_openai_api("chat_completions")
