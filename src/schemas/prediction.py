from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    """Модель запроса для предсказания"""
    context: str = Field(..., description="Контекст для предсказания следующего слова")


class PredictionResponse(BaseModel):
    """Модель ответа с предсказанием"""
    context: str = Field(..., description="Введённый контекст")
    next_word: str = Field(..., description="Предсказанное следующее слово")
