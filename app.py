from contextlib import asynccontextmanager
from fastapi import FastAPI
from src.config import API_TITLE, API_DESCRIPTION, API_VERSION, DATA_PATH, MODEL_ORDER, MODEL_TOKEN_TYPE
from src.types.enums import EnumTokenType
from src.services import PredictorService
from src.api.routes import router, set_predictor_service


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Управление жизненным циклом приложения"""
    token_type = EnumTokenType[MODEL_TOKEN_TYPE]
    predictor_service = PredictorService(
        data_path=DATA_PATH,
        token_type=token_type,
        order=MODEL_ORDER
    )
    set_predictor_service(predictor_service)
    yield
    


app = FastAPI(
    title=API_TITLE,
    description=API_DESCRIPTION,
    version=API_VERSION,
    lifespan=lifespan
)


app.include_router(router)