from pagamento import Pagamento

class PagamentoCartao(Pagamento):

    def pagar(self, valor):
        print(f"\nPagamento via Cartão realizado!")
        print(f"Valor pago: R$ {valor:.2f}")