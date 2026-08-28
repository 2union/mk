from ag2 import  tool

from app.agents.builder import build_agent
from app.agents.purchaser.agent import PurchaserAgent
from app.storage.products_store import ProductStore
from app.tools.memory import MemoryToolkit


class PantryKeeperAgent:
    def __init__(
        self,
        product_store: ProductStore,
        purchaser: PurchaserAgent,
        user_id: str = "default_user"
    ) -> None:
        @tool(name="product_store", description="Возвращает таблицу с остатками продуктов в markdown.", middleware=())
        def _leftovers()->str:
            return self.product_store.load_products_md_sync(self.user_id)

        self.product_store = product_store
        self.user_id = user_id
        self.agent = build_agent(
            agent_name="pantry_keeper",
            tools=[_leftovers, purchaser.get_tool()]
        )

    def get_tool(self):
        return self.agent.as_tool(description="Кладовщик, сообщает информацию о текущих остатках продуктов. Если продкутф нет, можно попросить купиь.")
