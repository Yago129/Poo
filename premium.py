from abc import ABC, abstractmethod

class Premium(ABC):

    @abstractmethod
    def baixar_jogo_gratis(self):
        pass

    @abstractmethod
    def desconto_exclusivo(self, preco):
        pass