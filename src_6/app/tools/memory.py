from typing import Annotated, Any, Callable, Iterable
from pathlib import Path

from ag2 import tool, Toolkit
from ag2.middleware import ToolMiddleware
from pydantic.fields import Field

from app.storage.history_store import HistoryStore


class MemoryToolkit(Toolkit):
    def __init__(
        self,
        history_store: HistoryStore,
        user_id: str = "default_user",
        *,
        middleware: Iterable[ToolMiddleware] = (),
    ) -> None:
        self.history_store = history_store
        self.user_id = user_id

        tools = [
            self.search(),
        ]

        super().__init__(
            *tools,
            name="memory_toolkit",
            middleware=middleware,
        )

    def search(self,
        *,
        name: str = "search_in_markdown",
        description: str = "Search the contents in history files. Returns text.",
        middleware: Iterable[ToolMiddleware] = (),
    ):
        @tool(name=name, description=description, middleware=middleware)
        def _search_in_markdown(query: Annotated[
            str,
            Field(description="Search information in the markdown history documents.")
        ]) -> str:
            results = self.history_store.search(
                user_id=self.user_id,
                query=query,
                max_matches=5
            )

            return "\n---\n".join(results)
        return _search_in_markdown
