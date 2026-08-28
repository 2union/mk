import os

from pathlib import Path

from app.storage.markdown_store import MarkdownStore


class ProfileStore:
    def __init__(self, store: MarkdownStore):
        self.store = store

    def _profile_path(self, user_id: str) -> Path:
        return Path(self.store.user_dir(user_id), "PROFILE.md")

    async def load_profile_md(self, user_id: str) -> str:
        p = self._profile_path(user_id)
        if not await self.store.exists(p):
            return ""
        return await self.store.read_text(p)

    async def upsert_profile_md(self, user_id: str, content: str) -> None:
        await self.store.write_text(self._profile_path(user_id), content)
