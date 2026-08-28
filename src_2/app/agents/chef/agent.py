import datetime as dt

from app.agents.builder import build_agent


class ChefAgent:
    def __init__(self):
        self.agent = build_agent(
            agent_name="chef"
        )
        self.request = self.agent
        self.messages = []

    async def ask(self, message: str) -> str | None:
        if not len(self.messages):
            self.request = self.agent

        self.messages.append(
            {
                "role": "user",
                "content": message,
            }
        )

        request = await self.request.ask(message)
        self.request = request

        if request.body is None:
            self.messages.pop()

        self.messages.append(
            {
                "role": "chef",
                "content": request.body,
            }
        )

        return request.body

    async def clear(self):
        self.messages = []
        print("Кулинарный контекст очищен.")

    async def chat(self):
        print("ИИ-шеф-повар готов к работе!")
        print("Например: «У меня есть курица, рис и морковь. Что приготовить?»")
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
