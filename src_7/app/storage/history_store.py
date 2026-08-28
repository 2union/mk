import os
import re
import datetime as dt

from pathlib import Path

from app.storage.markdown_store import MarkdownStore

class HistoryStore:
    def __init__(self, store: MarkdownStore):
        self.store = store

    def _history_dir(self, user_id: str) -> Path:
        return Path(self.store.user_dir(user_id), "history")

    def _day_path(self, user_id: str, day: dt.date) -> Path:
        return Path(self._history_dir(user_id), f"{day.isoformat()}.md")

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

    def search(self, user_id: str, query: str, max_matches: int = 40) -> list[str]:
        tokens = [t for t in re.findall(r"\w+", query.lower()) if len(t) >= 3]
        if not tokens:
            return []

        files = self.store.list_dir(self._history_dir(user_id))
        matches: list[str] = []
        for file_path in reversed(files):
            text = self.store.read_text_sync(file_path)
            parts = text.split("## Сообщение")
            blocks = ["## Сообщение" + part for part in parts[1:]]
            for block in reversed(blocks):
                low = block.lower()
                if any(token in low for token in tokens):
                    matches.append(block.strip())
                    if len(matches) >= max_matches:
                        return matches
        return matches

    async def read_all(self, user_id: str) -> str:
        files = [
            p for p in await self.store.list_dir(self._history_dir(user_id))
            if p.name.endswith(".md")
        ]
        texts = [await self.store.read_text(p) for p in files]
        return "\n\n".join(texts)
