from pydantic import BaseModel, Field

class ModelRequest(BaseModel):
    question: str = Field(..., description="Вопрос пользователя")

class ModelResponse(BaseModel):
    question: str | None = None
    answer: str | None = None
    model: str | None = None
    success: bool