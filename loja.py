class Loja:

    def __init__(self):
        self.__catalogo = []

    def adicionar_jogo(self, jogo):
        self.__catalogo.append(jogo)

    def listar_jogos(self):
        print("\n===== CATÁLOGO DA LOJA =====")

        if len(self.__catalogo) == 0:
            print("Nenhum jogo disponível.")
            return

        for i, jogo in enumerate(self.__catalogo, start=1):
            print(f"{i}. ", end="")
            jogo.mostrar()