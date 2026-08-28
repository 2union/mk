from typing import Any, Callable, Optional
from pathlib import Path

from ag2 import Agent
from ag2.config import OpenAIConfig

import config


def build_agent(
    agent_name: str,
    tools: list[Optional[Callable[..., Any]]] = []
) -> Agent:
    llm_config = OpenAIConfig(
        model=str(config.MODEL),
        api_key=config.OPENAI_API_KEY,
        base_url=config.OPENAI_API_URL,
        temperature=0.4
    )

    personality = Path("app/agents", agent_name, "PERSONALITY.md").read_text("utf-8")

    return Agent(
        name=agent_name,
        prompt=personality,
        config=llm_config,
        tools=tools
    )
