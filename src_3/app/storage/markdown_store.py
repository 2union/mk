import os
from pathlib import Path

import aiofiles


class MarkdownStore:
    def __init__(self, root_dir: str):
        self.root_dir = root_dir

    def user_dir(self, user_id: str) -> Path:
        return Path(self.root_dir, "users", str(user_id))

    async def read_text(self, path: Path) -> str:
        async with aiofiles.open(path, "r", encoding="utf-8") as f:
            return await f.read()

    async def write_text(self, path: Path, content: str) -> None:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        async with aiofiles.open(path, "w", encoding="utf-8") as f:
            await f.write(content)

    async def exists(self, path: Path) -> bool:
        return os.path.exists(path)
