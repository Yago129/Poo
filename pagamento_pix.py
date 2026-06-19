from pagamento import Pagamento

class PagamentoPix(Pagamento):

    def pagar(self, valor):
        print(f"\nPagamento via PIX realizado!")
        print(f"Valor pago: R$ {valor:.2f}")