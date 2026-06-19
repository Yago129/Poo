class Game:
    def __init__(self, nome, preco, categoria):
        self.__nome = nome
        self.__preco = preco
        self.__categoria = categoria

    @property
    def nome(self):
        return self.__nome

    @property
    def preco(self):
        return self.__preco

    @property
    def categoria(self):
        return self.__categoria

    def mostrar(self):
        print(f"{self.__nome} - R$ {self.__preco:.2f} ({self.__categoria})")