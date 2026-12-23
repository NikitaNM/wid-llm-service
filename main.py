from fastapi import FastAPI, HTTPException
from models import ModelRequest, ModelResponse
from provider import get_answer

app = FastAPI(
    title="WID LLM Service",
    description="FastAPI-сервис для ответов локальной LLM через Ollama",
    version="1.0.0",
)

@app.post("/model_answer", response_model=ModelResponse, summary="Ответ на вопрос пользователя")
def model_answer(payload: ModelRequest) -> ModelResponse:
    # Валидация пустого ввода: если строка пустая или из пробелов
    if not payload.question or not payload.question.strip():
        raise HTTPException(
            status_code=422,
            detail="Пользовательский ввод не может быть пустым.",
        )

    result = get_answer(payload.question)
    return ModelResponse(**result)