from abc import ABC, abstractmethod

class BaseFileReader(ABC):
    @abstractmethod
    def read(self, path: str) -> dict:
        pass
