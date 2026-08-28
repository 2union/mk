import asyncio

import config
from app.agents.chef.agent import ChefAgent
from app.storage.markdown_store import MarkdownStore
from app.storage.profile_store import ProfileStore

if __name__ == "__main__":
    markdown = MarkdownStore(config.DATA_DIR)
    profile = ProfileStore(markdown)
    agent = ChefAgent(profile_store=profile)
    try:
        asyncio.run(agent.chat())
    except KeyboardInterrupt:
        print("\nВыход.")
    except Exception:
        pass
