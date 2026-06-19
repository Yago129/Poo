
class Compra:

    def __init__(self, jogador, jogo, pagamento):
        self.jogador = jogador
        self.jogo = jogo
        self.pagamento = pagamento

    def finalizar(self):

        # Verifica se o jogador já possui o jogo
        if self.jogador.possui_jogo(self.jogo.nome):
            print(f"\n⚠️ Você já possui {self.jogo.nome} em sua biblioteca!")
            return

        # Realiza o pagamento
        self.pagamento.pagar(self.jogo.preco)

        # Adiciona o jogo à biblioteca
        self.jogador.adicionar_jogo(self.jogo)

        # Salva no histórico de compras
        tipo_pagamento = self.pagamento.__class__.__name__

        self.jogador.adicionar_historico(
            self.jogo,
            tipo_pagamento
        )

        print(
            f"\n✅ {self.jogo.nome} foi adicionado à biblioteca de {self.jogador.nome}!"
        )

