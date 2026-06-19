
from game import Game
from jogador import Jogador
from jogador_premium import JogadorPremium
from loja import Loja
from compra import Compra
from pagamento_pix import PagamentoPix
from pagamento_cartao import PagamentoCartao
from promocao_natal import PromocaoNatal
from promocao_blackfriday import PromocaoBlackFriday

# ==========================
# CRIANDO A LOJA
# ==========================

loja = Loja()

jogo1 = Game("Minecraft", 120, "Sandbox")
jogo2 = Game("GTA V", 80, "Ação")
jogo3 = Game("FIFA 26", 200, "Esporte")

loja.adicionar_jogo(jogo1)
loja.adicionar_jogo(jogo2)
loja.adicionar_jogo(jogo3)

# ==========================
# CRIANDO O JOGADOR
# ==========================

nome = input("Digite seu nome: ")

jogador = Jogador(nome)

premium = False

# ==========================
# MENU PRINCIPAL
# ==========================

while True:

    print("\n==============================")
    print("        LOJA DE GAMES")
    print("==============================")
    print("1 - Ver catálogo")
    print("2 - Comprar jogo")
    print("3 - Minha biblioteca")
    print("4 - Simular promoções")
    print("5 - Área Premium")
    print("6 - Histórico de Compras")
    print("7 - Sair")

    opcao = input("\nEscolha uma opção: ")

    # ==========================
    # CATÁLOGO
    # ==========================

    if opcao == "1":

        while True:

            loja.listar_jogos()

            print("\n0 - Voltar")

            voltar = input("\nEscolha: ")

            if voltar == "0":
                break

    # ==========================
    # COMPRAR JOGO
    # ==========================

    elif opcao == "2":

        while True:

            loja.listar_jogos()

            print("\n0 - Voltar")

            escolha = input("\nEscolha o jogo: ")

            if escolha == "0":
                break

            escolha = int(escolha)

            if escolha == 1:
                jogo = jogo1
            elif escolha == 2:
                jogo = jogo2
            elif escolha == 3:
                jogo = jogo3
            else:
                print("Opção inválida.")
                continue

            print("\nForma de pagamento")
            print("1 - PIX")
            print("2 - Cartão")

            pagamento = input("Escolha: ")

            if pagamento == "1":
                metodo = PagamentoPix()
            else:
                metodo = PagamentoCartao()

            compra = Compra(jogador, jogo, metodo)
            compra.finalizar()

            input("\nPressione ENTER para voltar...")

            break

    # ==========================
    # BIBLIOTECA
    # ==========================

    elif opcao == "3":

        while True:

            jogador.mostrar_biblioteca()

            print("\n0 - Voltar")

            voltar = input("\nEscolha: ")

            if voltar == "0":
                break

    # ==========================
    # PROMOÇÕES
    # ==========================

    elif opcao == "4":

        while True:

            loja.listar_jogos()

            print("\n0 - Voltar")

            escolha = input("\nEscolha um jogo: ")

            if escolha == "0":
                break

            escolha = int(escolha)

            if escolha == 1:
                jogo = jogo1
            elif escolha == 2:
                jogo = jogo2
            else:
                jogo = jogo3

            natal = PromocaoNatal()
            black = PromocaoBlackFriday()

            print(f"\nPreço original: R$ {jogo.preco:.2f}")
            print(f"Promoção Natal: R$ {natal.aplicar_desconto(jogo.preco):.2f}")
            print(f"Black Friday: R$ {black.aplicar_desconto(jogo.preco):.2f}")

            input("\nPressione ENTER para voltar...")

            break

    # ==========================
    # PREMIUM
    # ==========================

    elif opcao == "5":

        if not premium:

            resposta = input("\nDeseja assinar o Premium? (s/n): ")

            if resposta.lower() == "s":

                jogador = JogadorPremium(jogador.nome)
                premium = True

                print("\n⭐ Agora você é Premium!")

        else:

            while True:

                print("\n========== ÁREA PREMIUM ==========")
                print("1 - Receber jogo grátis")
                print("2 - Ver desconto Premium")
                print("0 - Voltar")

                escolha = input("\nEscolha: ")

                if escolha == "0":
                    break

                elif escolha == "1":

                    jogador.baixar_jogo_gratis()

                    input("\nPressione ENTER para voltar...")

                elif escolha == "2":

                    loja.listar_jogos()

                    numero = int(input("\nEscolha um jogo: "))

                    if numero == 1:
                        jogo = jogo1
                    elif numero == 2:
                        jogo = jogo2
                    else:
                        jogo = jogo3

                    novo_preco = jogador.desconto(jogo.preco)

                    print(f"\nPreço original: R$ {jogo.preco:.2f}")
                    print(f"Preço Premium: R$ {novo_preco:.2f}")

                    input("\nPressione ENTER para voltar...")

    # ==========================
    # HISTÓRICO
    # ==========================

    elif opcao == "6":

        while True:

            jogador.mostrar_historico()

            print("\n0 - Voltar")

            voltar = input("\nEscolha: ")

            if voltar == "0":
                break

    # ==========================
    # SAIR
    # ==========================

    elif opcao == "7":

        print("\nObrigado por utilizar a Loja de Games!")
        break

    else:

        print("\nOpção inválida!")

