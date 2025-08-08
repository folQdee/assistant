import os
from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()
client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=os.getenv("OPENROUTER_API"))

SYSTEMPROMPT = os.getenv("SYSTEMPROMPT")
ANALYZEPROMPT = os.getenv("ANALYZEPROMPT")
model = "deepseek/deepseek-chat-v3-0324:free"

def get_priority(task: str) -> str:
    response = client.chat.completions.create(
        model = model,
        messages = [
            {"role": "system", "content": SYSTEMPROMPT},
            {"role": "user", "content": f"Задача: {task}"}
        ]
    )
    text = response.choices[0].message.content.strip()
    print("Ответ модели:", text)
    for p in ["высокий", "средний", "низкий"]:
        if p in text.lower():
            print("Модель нашла слово")
            return p
    print("Был Вылет")
    return "СРЕДНИЙ"


def get_analysis(tasks: str)-> str:
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role":"system", "content":ANALYZEPROMPT},
            {"role":"user", "content":tasks}
        ]
    )
    text = response.choices[0].message.content.strip()
    print(text)
    return text
