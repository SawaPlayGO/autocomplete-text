from src.models.markov_chain import MarkovChainAutocomplete
from src.types.enums import EnumTokenType


class PredictorService:
    """Сервис для работы с моделью предсказания"""
    
    def __init__(self, data_path: str, token_type: EnumTokenType = EnumTokenType.WORD, order: int = 2):
        """
        Инициализирует сервис предсказания.
        
        Args:
            data_path: Путь к файлу с данными для обучения
            token_type: Тип токенизации (WORD или SYMBOL)
            order: Порядок цепи Маркова
        """
        self.model = MarkovChainAutocomplete(token_type, order)
        self._load_and_train(data_path)
    
    def _load_and_train(self, data_path: str) -> None:
        """
        Загружает данные и обучает модель.
        
        Args:
            data_path: Путь к файлу с данными
        """
        try:
            with open(data_path, "r", encoding="utf-8") as f:
                text = f.read()
                self.model.fit(text)
        except FileNotFoundError:
            raise FileNotFoundError(f"Файл данных не найден: {data_path}")
        except Exception as e:
            raise RuntimeError(f"Ошибка при обучении модели: {str(e)}")
    
    def predict(self, context: str) -> str:
        """
        Предсказывает следующее слово на основе контекста.
        
        Args:
            context: Контекст для предсказания
            
        Returns:
            Предсказанное слово
        """
        return self.model.predict(context)
