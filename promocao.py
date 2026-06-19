from abc import ABC, abstractmethod

class Promocao(ABC):

    @abstractmethod
    def aplicar_desconto(self, preco):
        pass