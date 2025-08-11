class Produto:
    def __init__(self, id_produto: int, nome: str, preco: float, descricao: str):
        self.id = id_produto
        self.nome = nome
        self.preco = preco
        self. descricao = descricao


    def exibirDetalhes(self) -> str:
        return f"ID: {self.id} | {self.nome} - R$ {self.preco:.2f}\n   Descrição: {self.descricao}"


class Cardapio:
    def __init__(self):
        self.itens = []
        self.proximoId = 1

    def adicionarNovoProduto(self, nome: str, preco: float, descricao: str):
        novoProduto = Produto(id_produto= self.proximoId, nome=nome, preco=preco, descricao=descricao)

        self.itens.append(novoProduto)
        self.proximoId += 1
        print(f"Produto '{nome}' adicionado com sucesso!")

    def listarCardapio(self):
        print("--- Cardápio Coffee Shops Tia Rosa ---")
        if not self.itens:
            print("O cardápio está vazio")
            return

        for item in self.itens:
            print(item.exibirDetalhes())
            print("-"*30)

    def buscarProdutoPorId(self, idProduto: int) -> Produto | None:
        for item in self.itens:
            if item.id == idProduto:
                return item

        return None
