import os
import datetime as dt
from typing import Protocol

from pathlib import Path

from app.storage.markdown_store import MarkdownStore

class HistoryStore:
    def __init__(self, store: MarkdownStore):
        self.store = store

    def _day_path(self, user_id: str, day: dt.date) -> Path:
        return Path(self.store.user_dir(user_id), "history", f"{day.isoformat()}.md")

    async def prepare_conversation_log(self, user_id: str, ts: dt.datetime):
        p = self._day_path(user_id, ts.date())
        if not await self.store.exists(p):
            await self.store.write_text(p, f"# История общения за {ts.date().isoformat()}\n\n")

    async def append_message(self, user_id: str, role: str, text: str, ts: dt.datetime) -> None:
        p = self._day_path(user_id, ts.date())
        if not await self.store.exists(p):
            await self.store.write_text(p, f"# История общения за {ts.date().isoformat()}\n\n")
        existing = await self.store.read_text(p)
        n = existing.count("## Сообщение")
        entry = (
            f"\n## Сообщение {n+1}\n"
            f"- Время: {ts.isoformat()}\n"
            f"- Роль: {role}\n"
            f"- Текст:\n{text}\n"
        )
        await self.store.write_text(p, existing + entry)
