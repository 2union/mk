import asyncio

import config
from app.agents.chef.agent import ChefAgent
from app.agents.pantry_keeper.agent import PantryKeeperAgent
from app.agents.purchaser.agent import PurchaserAgent
from app.storage.markdown_store import MarkdownStore
from app.storage.history_store import HistoryStore
from app.storage.profile_store import ProfileStore
from app.storage.products_store import ProductStore
from app.tools.memory import MemoryToolkit

if __name__ == "__main__":
    markdown = MarkdownStore(config.DATA_DIR)
    profile = ProfileStore(markdown)
    history = HistoryStore(markdown)
    products = ProductStore(markdown)
    memory = MemoryToolkit
    purchaser = PurchaserAgent()
    pantry_keeper = PantryKeeperAgent(product_store=products, purchaser=purchaser)
    agent = ChefAgent(
        profile_store=profile,
        history_store=history,
        memory_tool=memory,
        pantry_keeper=pantry_keeper,
    )
    try:
        asyncio.run(agent.chat())
    except KeyboardInterrupt:
        print("\nВыход.")
    except Exception:
        pass
