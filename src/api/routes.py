from fastapi import APIRouter, HTTPException

from src.schemas import PredictionRequest, PredictionResponse
from src.services import PredictorService

router = APIRouter(prefix="/api", tags=["prediction"])

# Инстанс сервиса будет инициализирован в приложении
predictor_service: PredictorService = None


def set_predictor_service(service: PredictorService) -> None:
    """
    Устанавливает экземпляр сервиса предсказания.
    
    Args:
        service: Экземпляр PredictorService
    """
    global predictor_service
    predictor_service = service


@router.post("/predict", response_model=PredictionResponse)
async def predict(request: PredictionRequest) -> PredictionResponse:
    """
    Предсказывает следующее слово на основе контекста.
    
    Args:
        request: Запрос с контекстом
        
    Returns:
        Ответ с предсказанным словом
        
    Raises:
        HTTPException: Если произошла ошибка при предсказании
    """
    try:
        if not request.context.strip():
            raise ValueError("Контекст не должен быть пустым")
        
        next_word = predictor_service.predict(request.context)
        
        if not next_word:
            raise HTTPException(
                status_code=400,
                detail="Не удалось предсказать следующее слово для данного контекста"
            )
        
        return PredictionResponse(context=request.context, next_word=next_word)
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка при предсказании: {str(e)}")


@router.get("/health")
async def health_check():
    return {"status": "healthy", "service": "autocomplete-api"}
