import os
from openai import OpenAI

# Ollama имеет OpenAI-совместимый endpoint
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # ключ любой
)

MODEL_NAME = os.getenv("OLLAMA_MODEL", "qwen2.5:7b")

def get_answer(question: str) -> dict:
    """
    Отправляет вопрос в локальную модель Ollama через OpenAI SDK.
    Возвращает структуру для ModelResponse.
    """
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": question}],
        )
        answer = response.choices[0].message.content
        return {
            "question": question,
            "answer": answer,
            "model": MODEL_NAME,
            "success": True,
        }
    except Exception as e:
        # Если модель недоступна — возвращаем success=False и None в остальных полях
        return {
            "question": None,
            "answer": None,
            "model": None,
            "success": False,
        }