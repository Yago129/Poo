from jogador import Jogador

class JogadorPremium(Jogador):

    def __init__(self, nome):
        super().__init__(nome)

    def baixar_jogo_gratis(self):
        print("\n🎁 Você recebeu um jogo grátis!")

    def desconto(self, preco):
        return preco * 0.9