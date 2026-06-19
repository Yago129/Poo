
class Jogador:

    def __init__(self, nome):
        self.__nome = nome
        self.__biblioteca = []
        self.__historico = []

    @property
    def nome(self):
        return self.__nome

    def adicionar_jogo(self, jogo):
        self.__biblioteca.append(jogo)

    def mostrar_biblioteca(self):
        print(f"\n===== BIBLIOTECA DE {self.__nome.upper()} =====")

        if len(self.__biblioteca) == 0:
            print("Nenhum jogo comprado.")
            return

        for jogo in self.__biblioteca:
            jogo.mostrar()

    # Verifica se o jogador já possui o jogo
    def possui_jogo(self, nome_jogo):

        for jogo in self.__biblioteca:
            if jogo.nome == nome_jogo:
                return True

        return False

    # Adiciona uma compra ao histórico
    def adicionar_historico(self, jogo, pagamento):

        self.__historico.append({
            "jogo": jogo.nome,
            "valor": jogo.preco,
            "pagamento": pagamento
        })

    # Mostra o histórico de compras
    def mostrar_historico(self):

        print(f"\n===== HISTÓRICO DE {self.__nome.upper()} =====")

        if len(self.__historico) == 0:
            print("Nenhuma compra realizada.")
            return

        for i, compra in enumerate(self.__historico, start=1):
            print(
                f"{i}. {compra['jogo']} | "
                f"R$ {compra['valor']:.2f} | "
                f"{compra['pagamento']}"
            )


