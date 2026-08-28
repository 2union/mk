from typing import Annotated

import ag2.tools
from ag2 import tool
from pydantic import Field

from app.agents.builder import build_agent
from app.mcp.vkusvill import VkusvillMcpClient


class PurchaserAgent:
    def __init__(
        self,
        user_id: str = "default_user"
    ) -> None:
        vv = VkusvillMcpClient()
        @tool(name="mcp_product_search", description="MCP - ищет запрашиваемые продукты в магазине", middleware=())
        def _search(query: Annotated[
            str,
            Field(description="Search product in shop")
        ])->str:
            return vv.products_search(q=query)

        @tool(name="mcp_cart", description="MCP - возвращает ссылку на корзину для покупки", middleware=())
        def _cart(products: Annotated[
            list,
            Field(description="Products for cart.")
        ])->str:
            return vv.cart_link_create(products)

        self.user_id = user_id
        self.agent = build_agent(
            agent_name="purchaser",
            tools=[_search, _cart]
        )

    def get_tool(self):
        return self.agent.as_tool(description="Закупщик, закупает необходимые продукты.")
