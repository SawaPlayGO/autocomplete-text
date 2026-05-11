import abc
from typing import List

class AutocompleteModel(abc.ABC):
    @abc.abstractmethod
    def fit(self, data: str, save_to_json: bool = False) -> None:
        pass

    @abc.abstractmethod
    def predict(self, context: str, top_k: int = 5) -> List[str]:
        pass

    @abc.abstractmethod
    def load(self, file_name: str) -> None:
        pass