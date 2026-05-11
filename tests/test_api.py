import pytest
from fastapi.testclient import TestClient
from src.types.enums import EnumTokenType
from src.services import PredictorService
from src.api.routes import set_predictor_service
from app import app


@pytest.fixture
def predictor_service():
    """Создает сервис предсказания для тестирования"""
    text = "один два три четыре пять один два три"
    service = PredictorService.__new__(PredictorService)
    service.model = None
    
    from src.models.markov_chain import MarkovChainAutocomplete
    service.model = MarkovChainAutocomplete(EnumTokenType.WORD, 2)
    service.model.fit(text)
    return service


@pytest.fixture
def client(predictor_service):
    """Создает тестовый клиент FastAPI"""
    set_predictor_service(predictor_service)
    return TestClient(app)


class TestPredictionAPI:
    """Тесты для API предсказания"""
    
    def test_health_check(self, client):
        """Проверяет эндпоинт здоровья"""
        response = client.get("/api/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
    
    def test_root_endpoint(self, client):
        """Проверяет корневой эндпоинт"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "endpoints" in data
    
    def test_predict_with_valid_context(self, client):
        """Проверяет предсказание с валидным контекстом"""
        response = client.post(
            "/api/predict",
            json={"context": "один два"}
        )
        assert response.status_code == 200
        data = response.json()
        assert "context" in data
        assert "next_word" in data
    
    def test_predict_with_empty_context(self, client):
        """Проверяет, что пустой контекст вызывает ошибку"""
        response = client.post(
            "/api/predict",
            json={"context": ""}
        )
        assert response.status_code == 400
    
    def test_predict_with_whitespace_only_context(self, client):
        """Проверяет, что контекст только с пробелами вызывает ошибку"""
        response = client.post(
            "/api/predict",
            json={"context": "   "}
        )
        assert response.status_code == 400
