import pytest
from src.models.markov_chain import MarkovChainAutocomplete
from src.types.enums import EnumTokenType


class TestMarkovChainAutocomplete:
    """Тесты для класса MarkovChainAutocomplete"""
    
    @pytest.fixture
    def model(self):
        """Создает экземпляр модели для тестирования"""
        return MarkovChainAutocomplete(EnumTokenType.WORD, 2)
    
    def test_model_initialization(self, model):
        """Проверяет инициализацию модели"""
        assert model.order == 2
        assert model.token_type == EnumTokenType.WORD
        assert model.transitions == {}
    
    def test_fit_with_sufficient_tokens(self, model):
        """Проверяет обучение модели с достаточным количеством токенов"""
        text = "один два три четыре пять шесть"
        model.fit(text)
        assert len(model.transitions) > 0
    
    def test_fit_with_insufficient_tokens(self, model):
        """Проверяет, что обучение с недостаточным количеством токенов вызывает ошибку"""
        text = "один два"
        with pytest.raises(ValueError):
            model.fit(text)
    
    def test_predict_with_valid_context(self, model):
        """Проверяет предсказание с валидным контекстом"""
        text = "кот кот кот кот кот кот кот кот кот кот кот кот кот кот"
        model.fit(text)
        prediction = model.predict("кот кот")
        assert prediction == "кот"
    
    def test_predict_with_unknown_context(self, model):
        """Проверяет предсказание с неизвестным контекстом"""
        text = "один два три четыре пять"
        model.fit(text)
        prediction = model.predict("неизвестный контекст")
        assert prediction == ""
    
    def test_predict_with_insufficient_context(self, model):
        """Проверяет предсказание с недостаточным количеством токенов в контексте"""
        text = "один два три четыре пять"
        model.fit(text)
        prediction = model.predict("один")
        assert prediction == ""
    
    def test_symbol_tokenization(self):
        """Проверяет токенизацию по символам"""
        model = MarkovChainAutocomplete(EnumTokenType.SYMBOL, 2)
        text = "aaabbbcccddd"
        model.fit(text)
        assert len(model.transitions) > 0
        prediction = model.predict("aa")
        assert prediction == "a"
