from __future__ import annotations

import asyncio
import os
import sys
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_core.models import ModelFamily
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv


DEFAULT_BASE_URL = "https://api.tokenfactory.nebius.com/v1/"
DEFAULT_MODEL = "Qwen/Qwen3-30B-A3B"

SYSTEM_MESSAGE = """
You are a concise AutoGen starter assistant.
Use the get_current_time tool whenever the user asks about the current date,
time, timezone, clock, or schedule context. For other requests, answer clearly
and keep the tone friendly.
""".strip()


def get_current_time(timezone: str = "UTC") -> str:
    """Return the current date and time for an IANA timezone such as UTC or America/Phoenix."""
    try:
        tz = ZoneInfo(timezone)
    except ZoneInfoNotFoundError:
        return (
            f"Unknown timezone '{timezone}'. Use a valid IANA timezone such as "
            "'UTC', 'Asia/Kolkata', or 'America/New_York'."
        )

    now = datetime.now(tz)
    return f"The current time in {timezone} is {now:%Y-%m-%d %H:%M:%S %Z}."


def build_model_client() -> OpenAIChatCompletionClient:
    api_key = os.getenv("NEBIUS_API_KEY")
    if not api_key:
        raise RuntimeError(
            "NEBIUS_API_KEY is missing. Copy .env.example to .env and add your Nebius API key."
        )

    return OpenAIChatCompletionClient(
        model=os.getenv("NEBIUS_MODEL", DEFAULT_MODEL),
        api_key=api_key,
        base_url=os.getenv("NEBIUS_BASE_URL", DEFAULT_BASE_URL),
        parallel_tool_calls=False,
        model_info={
            "vision": False,
            "function_calling": True,
            "json_output": True,
            "structured_output": True,
            "family": ModelFamily.UNKNOWN,
        },
    )


def read_task(args: list[str]) -> str:
    if args:
        return " ".join(args).strip()

    try:
        task = input("Ask the AutoGen assistant: ").strip()
    except EOFError:
        task = ""

    return task or "What time is it right now in UTC?"


async def run_agent(task: str) -> None:
    model_client = build_model_client()
    assistant = AssistantAgent(
        name="nebius_assistant",
        model_client=model_client,
        tools=[get_current_time],
        system_message=SYSTEM_MESSAGE,
        reflect_on_tool_use=True,
        model_client_stream=True,
    )

    try:
        stream = assistant.run_stream(task=task)
        await Console(stream, output_stats=True)
    finally:
        await model_client.close()


def main() -> None:
    load_dotenv()
    task = read_task(sys.argv[1:])

    try:
        asyncio.run(run_agent(task))
    except RuntimeError as exc:
        raise SystemExit(f"Configuration error: {exc}") from exc


if __name__ == "__main__":
    main()
