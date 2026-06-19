from promocao import Promocao

class PromocaoNatal(Promocao):

    def aplicar_desconto(self, preco):
        return preco * 0.8