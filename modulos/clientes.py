class Cliente:
    def __init__(self, idCLiente: int, nome: str, telefone: str):
        self.id = idCLiente
        self.nome = nome
        self.telefone = telefone

    def exibirInfo(self) -> str:
        return f"ID: {self.id} | Nome: {self.nome} | Telefone: {self.telefone}"


class GerenciadorClientes:
    def __init__(self):
        self.clientes = []
        self._proximo_id = 1

    def adicionar_novo_cliente(self, nome: str, telefone: str):
        novo_cliente = Cliente(self._proximo_id, nome, telefone)
        self.clientes.append(novo_cliente)
        self._proximo_id += 1
        print(f"Cliente '{nome}' cadastrado com sucesso!")

    def listar_clientes(self):
        if not self.clientes:
            print("Nenhum cliente cadastrado.")
            return

        for cliente in self.clientes:
            print(cliente.exibirInfo())

    def buscar_cliente_por_id(self, id_cliente: int) -> Cliente | None:
        for cliente in self.clientes:
            if cliente.id == id_cliente:
                return cliente
        return None
