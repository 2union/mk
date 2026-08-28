import json
from shlex import join
import urllib.error
import urllib.request

import config

OPENAI_API_KEY = config.OPENAI_API_KEY
OPENAI_API_URL = config.OPENAI_API_URL
MODEL = config.MODEL


def send_message(messages):
    data = {"model": MODEL, "messages": messages, "temperature": 0.7}

    request = urllib.request.Request(
        f"{OPENAI_API_URL}/chat/completions",
        data=json.dumps(data).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {OPENAI_API_KEY}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request) as response:
            response_data = json.loads(response.read().decode("utf-8"))
            return response_data["choices"][0]["message"]["content"]

    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8")
        print("Ошибка API:")
        print(error_body)
        return None

    except Exception as e:
        print(f"Неожиданная ошибка: {e}")
        return None


def chat():
    if not OPENAI_API_KEY:
        print("Ошибка: переменная окружения OPENAI_API_KEY не задана.")
        print("Задайте её перед запуском программы.")
        return

    messages = [
        {
            "role": "system",
            "content": "Ты полезный ассистент. Отвечай кратко и понятно.",
        }
    ]

    print("Консольный чат с LLM")
    print("Введите сообщение и нажмите Enter.")
    print("Команды: /exit — выход, /clear — очистить контекст")
    print()

    while True:
        user_input = input("Вы: ").strip()

        if not user_input:
            continue

        if user_input == "/exit":
            print("Выход.")
            break

        if user_input == "/clear":
            messages = [
                {
                    "role": "system",
                    "content": "Ты полезный ассистент. Отвечай кратко и понятно.",
                }
            ]
            print("Контекст очищен.")
            continue

        messages.append({"role": "user", "content": user_input})

        assistant_reply = send_message(messages)

        if assistant_reply is None:
            messages.pop()
            continue

        messages.append({"role": "assistant", "content": assistant_reply})

        print()
        print(f"LLM: {assistant_reply}")
        print()


if __name__ == "__main__":
    chat()
