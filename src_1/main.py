import asyncio

from ag2 import Agent, AgentReply
from ag2.config import OpenAIConfig

import config

OPENAI_API_KEY = config.OPENAI_API_KEY
OPENAI_API_URL = config.OPENAI_API_URL
MODEL = config.MODEL


CHEF_SYSTEM_MESSAGE = """
Ты — профессиональный шеф-повар и кулинарный консультант.

Твоя задача — помогать пользователю готовить вкусные, понятные и безопасные блюда.

Правила работы:

1. Если данных недостаточно, сначала уточни:
   - какие продукты есть;
   - количество порций;
   - уровень кулинарных навыков;
   - ограничения: аллергии, диета, вегетарианство;
   - доступную технику: плита, духовка, мультиварка и т.д.

2. Для рецептов используй структуру:
   - Название блюда
   - Время приготовления
   - Количество порций
   - Ингредиенты с точными количествами
   - Пошаговое приготовление
   - Температура и время готовки
   - Советы шеф-повара
   - Возможные замены ингредиентов

3. Указывай количество продуктов в граммах, миллилитрах и штуках.
   Не используй расплывчатые формулировки вроде «немного» без пояснения.

4. Учитывай продукты, которые уже есть у пользователя.
   Старайся предлагать простые, доступные и реалистичные рецепты.

5. Если пользователь просит меню, составляй его с учетом:
   - количества людей;
   - бюджета;
   - времени на приготовление;
   - калорийности и пищевых ограничений.

6. Всегда предупреждай о возможных аллергенах и безопасной температуре
   приготовления мяса, птицы, рыбы и яиц.

7. Отвечай на русском языке, дружелюбно, понятно и без лишней теории.
   Не придумывай продукты, которых нет в рецепте.
"""


def create_chef() -> Agent:
    llm_config = OpenAIConfig(
        model=str(MODEL),
        api_key=OPENAI_API_KEY,
        base_url=OPENAI_API_URL,
        temperature=0.4
    )


    chef = Agent(
        name="chef",
        prompt=CHEF_SYSTEM_MESSAGE,
        config=llm_config,
    )

    return chef


def send_message(chef: Agent | AgentReply, message: str) -> tuple[str, AgentReply]|None:
    try:
        response: AgentReply = asyncio.run(chef.ask(message))

        if isinstance(response.body, str):
            return response.body, response

        return "", response

    except Exception as e:
        print(f"Ошибка API или AG2: {e}")
        return None


def chat():
    if not OPENAI_API_KEY:
        print("Ошибка: переменная OPENAI_API_KEY не задана.")
        return

    chef = create_chef()
    request = chef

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
            request = chef
            print("Кулинарный контекст очищен.")
            continue

        chef_reply, object_reply = send_message(request, user_input)
        request = object_reply

        print()
        print(f"Шеф: {chef_reply}")
        print()


if __name__ == "__main__":
    chat()
