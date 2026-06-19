from promocao import Promocao

class PromocaoBlackFriday(Promocao):

    def aplicar_desconto(self, preco):
        return preco * 0.5