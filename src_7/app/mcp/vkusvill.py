import re
import json
from typing import Any

import httpx

import config


class VkusvillMcpClient:
    def _call(self, tool_name: str, arguments: dict[str, Any]) -> Any:
        payload = {"tool": tool_name, "arguments": arguments}
        with httpx.Client(timeout=40) as client:
            r = client.post(config.VKUSVILL_MCP_URL, json=payload)
            r.raise_for_status()
            return r.text

    def products_search(self, q: str, page: int = 1, sort: str = "popularity") -> Any:
        return self._call("vkus_products_search", {"q": q, "page": page, "sort": sort})

    def product_details(self, xml_id: str) -> Any:
        return self._call("vkus_product_details", {"xml_id": xml_id})

    def cart_link_create(self, products: list[dict[str, Any]]) -> Any:
        return self._call("vkus_cart_link_create", {"products": products})
