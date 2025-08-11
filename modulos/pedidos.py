from datetime import datetime

from modulos.clientes import Cliente
from modulos.cardapio import Produto

class Pedido:
    def __init__(self, cliente: Cliente):
        self.cliente = cliente
        self.itensComprados = []
        self.total = 0.0
        self.data_hora = datetime.now()

    def adicionarItem(self, produto = Produto):
        self.itensComprados.append(produto)
        self.total += produto.preco
        print(f"Item '{produto.nome}' adicionado ao pedido.")

    def gerar_recibo(self):
        print("\n===== RECIBO DO PEDIDO =====")
        print(f"Data: {self.data_hora.strftime('%d/%m/%Y %H:%M:%S')}")
        print(f"Cliente: {self.cliente.nome}")
        print("------------------------------")
        print("Itens Comprados:")
        if not self.itensComprados:
            print("  Nenhum item no pedido.")
        else:
            for item in self.itensComprados:
                print(f"  - {item.nome}: R$ {item.preco:.2f}")
        print("------------------------------")
        print(f"TOTAL DO PEDIDO: R$ {self.total:.2f}")
        print("============================\n")


class GerenciadorPedidos:
    def __init__(self):
        self.historico_pedidos = []

    def registrar_pedido(self, pedido: Pedido):
        self.historico_pedidos.append(pedido)