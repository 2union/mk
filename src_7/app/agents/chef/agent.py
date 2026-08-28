from datetime import datetime as dt, timezone as tz

from ag2 import AgentReply, tools
from ag2.tools.skills import SkillsToolkit
from ag2.tools.skills.runtime import LocalRuntime

from app.agents.builder import build_agent
from app.agents.pantry_keeper.agent import PantryKeeperAgent
from app.storage.history_store import HistoryStore
from app.storage.profile_store import ProfileStore
from app.tools.memory import MemoryToolkit


LOAD_USER_PROMPT = "О пользователе известны следующие данные:\n {user} " \
    "\nИзучи их и поприветсвуй этого пользователя как буд-то он только что подключился к беседе, " \
    "предложи приготовить что-нибудь согласно его профилю."

class ChefAgent:
    def __init__(
        self,
        profile_store: ProfileStore,
        history_store: HistoryStore,
        memory_tool: type[MemoryToolkit],
        pantry_keeper: PantryKeeperAgent,
        user_id: str = "default_user"
    ) -> None:
        self.profile_store = profile_store
        self.history_store = history_store
        self.memory_tool = memory_tool
        self.user_id = user_id
        skills = SkillsToolkit(LocalRuntime("./skills"))
        self.agent = build_agent(
            agent_name="chef",
            tools=[
                self.memory_tool(self.history_store, self.user_id),
                pantry_keeper.get_tool(),
                skills.load_skill()
            ]
        )
        self.request = self.agent
        self.messages = []

    async def ask(self, message: str) -> str | None:
        request = await self.request.ask(message)
        self.request = request

        if request.body is None:
            return

        await self.history_store.append_message(
            user_id=self.user_id,
            role="user",
            text=message,
            ts=dt.now(tz.utc)
        )

        await self.history_store.append_message(
            user_id=self.user_id,
            role="chef",
            text=request.body,
            ts=dt.now(tz.utc)
        )

        return request.body

    async def clear(self) -> None:
        self.request = self.agent
        print("Кулинарный контекст очищен.")

    async def add_user_context(self) -> str:
        prof = await self.profile_store.load_profile_md(self.user_id)
        response = await self.agent.ask(LOAD_USER_PROMPT.format(user=prof))
        self.request = response
        return response.body if response.body else ""

    async def chat(self) -> None:
        print("ИИ-шеф-повар загружает необходимую информацию...")
        print(await self.add_user_context())
        await self.history_store.prepare_conversation_log(self.user_id, dt.now(tz.utc))
        print("Команды: /exit — выход, /clear — очистить контекст")
        print()

        while True:
            user_input = input("Вы: ").strip()

            if not user_input:
                continue

            if user_input == "/exit":
                print("До свидания!")
                break

            if user_input == "/clear":
                await self.clear()
                continue

            chef_reply = await self.ask(user_input)

            print()
            print(f"Шеф: {chef_reply}")
            print()
