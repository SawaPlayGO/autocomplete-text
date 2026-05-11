import json
import time
import os
from typing import Dict, Tuple, List

from .base import AutocompleteModel
from ..types.enums import EnumTokenType

class MarkovChainAutocomplete(AutocompleteModel):
    """
    Реализация автодополнения текста на основе цепей Маркова.
    
    Модель обучается на статистической вероятности появления следующего токена 
    (слова или символа) в зависимости от предыдущего контекста заданной длины.

    Attributes:
        order (int): Глубина памяти модели (количество предыдущих токенов).
        token_type (EnumTokenType): Тип токенизации (по словам или по символам).
        transitions (dict): Словарь переходов состояний и частоты их появления.
    """

    def __init__(self, token_type: EnumTokenType, order: int) -> None:
        """
        Инициализирует экземпляр цепи Маркова.

        Args:
            token_type (EnumTokenType): Режим работы модели (WORD или SYMBOL).
            order (int): Сколько токенов учитывать для предсказания. 
                         Чем выше значение, тем точнее, но специфичнее предсказания.
        """
        self.order = order
        self.token_type = token_type
        self.transitions: Dict[Tuple[str, ...], Dict[str, int]] = {}
        
        self.__save_path = os.path.join("src", "autocomplete", "data")

    def fit(self, data: str, save_to_json: bool = False) -> None:
        """
        Обучает модель на предоставленном текстовом корпусе.

        Разбивает текст на токены, формирует цепочки состояний и подсчитывает 
        частоту появления каждого следующего токена.

        Args:
            data (str): Строка с текстом для обучения.
            save_to_json (bool): Если True, после обучения сохранит модель в файл.

        Raises:
            ValueError: Если количество токенов в данных меньше, чем порядок (order) модели.
        """
        tokens = self.__tokenize(data)
        
        if len(tokens) <= self.order:
            raise ValueError(f"Недостаточно токенов для обучения с порядком {self.order}")

        for i in range(len(tokens) - self.order):
            state = tuple(tokens[i : i + self.order])
            next_token = tokens[i + self.order]
            
            if state not in self.transitions:
                self.transitions[state] = {}
            
            self.transitions[state][next_token] = self.transitions[state].get(next_token, 0) + 1

        if save_to_json:
            self.__save_to_json()

    def load(self, file_name: str) -> None:
        """
        Загружает веса модели и конфигурацию из JSON файла.

        Восстанавливает параметры order и token_type, а также пересобирает 
        словарь переходов, конвертируя строковые ключи обратно в кортежи.

        Args:
            file_name (str): Имя файла в папке данных (например, 'markov-123.json').

        Raises:
            FileNotFoundError: Если файл по указанному пути не найден.
        """
        path = os.path.join(self.__save_path, file_name)
        if not os.path.exists(path):
            raise FileNotFoundError(f"Файл модели не найден по пути: {path}")

        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        metadata = data.get("metadata", {})
        self.order = metadata.get("order", self.order)
        self.token_type = EnumTokenType[metadata.get("token_type", self.token_type.name)]
        
        raw_transitions = data.get("transitions", {})
        self.transitions = {}
        
        for key, next_tokens in raw_transitions.items():
            if self.token_type == EnumTokenType.WORD:
                state = tuple(key.split())
            else:
                state = tuple(list(key))
            self.transitions[state] = next_tokens

    def predict(self, text: str) -> str:
        """
        Предсказывает наиболее вероятное продолжение для введенного текста.

        Анализирует последние (self.order) токенов входного текста и находит 
        токен с максимальной частотой появления в базе данных модели.

        Args:
            text (str): Введенная пользователем строка (контекст).

        Returns:
            str: Предсказанный токен (слово или символ). 
                 Возвращает пустую строку, если контекст не найден или данных недостаточно.
        """
        tokens = self.__tokenize(text)
        
        if len(tokens) < self.order:
            return ""

        state = tuple(tokens[-self.order:])
        
        if state not in self.transitions:
            return ""

        options = self.transitions[state]
        predicted_token = max(options, key=options.get)
        
        return predicted_token

    def __tokenize(self, data: str) -> List[str]:
        """
        Разбивает входную строку на список токенов.

        Args:
            data (str): Исходный текст.

        Returns:
            List[str]: Список слов или список символов в зависимости от настроек модели.
        """
        if self.token_type == EnumTokenType.WORD:
            return data.split()
        elif self.token_type == EnumTokenType.SYMBOL:
            return list(data)
        return []

    def __save_to_json(self) -> None:
        """
        Сериализует текущее состояние модели в JSON файл.

        Создает директорию для данных, если она отсутствует. Формирует метаданные 
        для корректного восстановления модели при загрузке.
        """
        if not os.path.exists(self.__save_path):
            os.makedirs(self.__save_path, exist_ok=True)

        separator = " " if self.token_type == EnumTokenType.WORD else ""
        
        serializable_transitions = {
            separator.join(k): v for k, v in self.transitions.items()
        }

        output = {
            "metadata": {
                "model_type": "markov_chain",
                "token_type": self.token_type.name,
                "order": self.order,
                "timestamp": time.time()
            },
            "transitions": serializable_transitions
        }

        file_full_path = os.path.join(self.__save_path, f"markov-{int(time.time())}.json")
        with open(file_full_path, 'w', encoding='utf-8') as f:
            json.dump(output, f, ensure_ascii=False, indent=4)