import os

from pathlib import Path

from app.storage.markdown_store import MarkdownStore


class ProductStore:
    def __init__(self, store: MarkdownStore):
        self.store = store

    def _products_path(self, user_id: str) -> Path:
        return Path(self.store.user_dir(user_id), "PRODUCTS.md")

    async def load_products_md(self, user_id: str) -> str:
        p = self._products_path(user_id)
        if not await self.store.exists(p):
            return ""
        return await self.store.read_text(p)

    def load_products_md_sync(self, user_id: str) -> str:
        p = self._products_path(user_id)
        if not self.store.exists_sync(p):
            return ""
        return self.store.read_text_sync(p)

    async def upsert_products_md(self, user_id: str, content: str) -> None:
        await self.store.write_text(self._products_path(user_id), content)
