import json
from modulos.utilitarios import limpar_tela, exibir_cabecalho, pausar
from modulos.cardapio import Cardapio, Produto
from modulos.clientes import Cliente, GerenciadorClientes
from modulos.pedidos import Pedido, GerenciadorPedidos


def salvar_dados(cardapio: Cardapio, clientes: GerenciadorClientes):
    dados_produtos = []
    for produto in cardapio.itens:
        # Usamos o nome do parâmetro do __init__ como chave no dicionário
        dados_produtos.append({
            'id': produto.id,
            'nome': produto.nome,
            'preco': produto.preco,
            'descricao': produto.descricao
        })
    with open('dados/produtos.json', 'w', encoding='utf-8') as f:
        json.dump(dados_produtos, f, indent=4, ensure_ascii=False)

    dados_clientes = []
    for cliente in clientes.clientes:
        # Usamos o nome do parâmetro do __init__ como chave no dicionário
        dados_clientes.append({
            'id': cliente.id,
            'nome': cliente.nome,
            'telefone': cliente.telefone
        })
    with open('dados/clientes.json', 'w', encoding='utf-8') as f:
        json.dump(dados_clientes, f, indent=4, ensure_ascii=False)

    print("Dados salvos com sucesso!")


def carregar_dados(cardapio: Cardapio, clientes: GerenciadorClientes):
    try:
        with open('dados/produtos.json', 'r', encoding='utf-8') as f:
            dados_produtos = json.load(f)
            for dado in dados_produtos:
                cardapio.itens.append(Produto(**dado))
            if cardapio.itens:
                cardapio._proximo_id = max(p.id for p in cardapio.itens) + 1

        with open('dados/clientes.json', 'r', encoding='utf-8') as f:
            dados_clientes = json.load(f)
            for dado in dados_clientes:
                clientes.clientes.append(Cliente(**dado))
            if clientes.clientes:
                clientes._proximo_id = max(c.id for c in clientes.clientes) + 1

        print("Dados carregados com sucesso!")
    except FileNotFoundError:
        print("Arquivos de dados não encontrados. Iniciando com sistema vazio.")
    except Exception as e:
        print(f"Ocorreu um erro ao carregar os dados: {e}")


def menu_gerenciar_cardapio(cardapio: Cardapio):
    while True:
        exibir_cabecalho("Gerenciar Cardápio")
        print("[1] Adicionar Novo Produto")
        print("[2] Listar Cardápio")
        print("[3] Voltar ao Menu Principal")

        escolha = input(">> Escolha uma opção: ")

        if escolha == '1':
            nome = input("Nome do produto: ")
            try:
                preco = float(input("Preço do produto: R$ "))
                descricao = input("Descrição do produto: ")
                cardapio.adicionarNovoProduto(nome, preco, descricao)
            except ValueError:
                print("Erro: Preço inválido. Deve ser um número.")
            pausar()
        elif escolha == '2':
            exibir_cabecalho("Cardápio Completo")
            cardapio.listarCardapio()
            pausar()
        elif escolha == '3':
            break
        else:
            print("Opção inválida!")
            pausar()


def menu_gerenciar_clientes(clientes: GerenciadorClientes):
    while True:
        exibir_cabecalho("Gerenciar Clientes")
        print("[1] Cadastrar Novo Cliente")
        print("[2] Listar Clientes")
        print("[3] Voltar ao Menu Principal")

        escolha = input(">> Escolha uma opção: ")

        if escolha == '1':
            nome = input("Nome do cliente: ")
            telefone = input("Telefone do cliente: ")
            clientes.adicionar_novo_cliente(nome, telefone)
            pausar()
        elif escolha == '2':
            exibir_cabecalho("Clientes Cadastrados")
            clientes.listar_clientes()
            pausar()
        elif escolha == '3':
            break
        else:
            print("Opção inválida!")
            pausar()


def menu_registrar_pedido(cardapio: Cardapio, clientes: GerenciadorClientes, pedidos: GerenciadorPedidos):
    exibir_cabecalho("Registrar Novo Pedido")
    cliente_selecionado = None

    while True:
        print("[1] Usar cliente existente")
        print("[2] Cadastrar novo cliente para este pedido")
        print("[3] Voltar ao menu principal")
        escolha_cliente = input(">> Escolha uma opção: ")

        if escolha_cliente == '1':
            if not clientes.clientes:
                print("\nNenhum cliente cadastrado. Por favor, cadastre um novo cliente primeiro.")
                pausar()
                continue

            print("\nSelecione o cliente:")
            clientes.listar_clientes()
            try:
                id_cliente = int(input(">> Digite o ID do cliente: "))
                cliente_selecionado = clientes.buscar_cliente_por_id(id_cliente)
                if not cliente_selecionado:
                    print("ID de cliente inválido!")
                    pausar()
                    continue
                else:
                    break
            except ValueError:
                print("ID inválido. Deve ser um número.")
                pausar()

        elif escolha_cliente == '2':
            print("\n--- Cadastro de Novo Cliente ---")
            nome = input("Nome do novo cliente: ")
            telefone = input("Telefone do novo cliente: ")
            clientes.adicionar_novo_cliente(nome, telefone)
            cliente_selecionado = clientes.clientes[-1]
            print(f"\nCliente '{cliente_selecionado.nome}' selecionado para o pedido.")
            pausar()
            break

        elif escolha_cliente == '3':
            return # Sai da função

        else:
            print("Opção inválida!")
            pausar()


    novo_pedido = Pedido(cliente_selecionado)

    while True:
        exibir_cabecalho(f"Pedido para: {cliente_selecionado.nome}")
        print("Itens disponíveis:")
        cardapio.listarCardapio()
        print("\nDigite o ID do produto para adicionar ao pedido.")
        print("Digite 'F' para finalizar o pedido.")

        escolha_produto = input(">> ID do produto: ").upper()

        if escolha_produto == 'F':
            if not novo_pedido.itensComprados:
                print("Nenhum item adicionado. Pedido cancelado.")
            else:
                pedidos.registrar_pedido(novo_pedido)
                novo_pedido.gerar_recibo()
                print("Pedido registrado com sucesso!")
            pausar()
            break

        try:
            id_produto = int(escolha_produto)
            produto_selecionado = cardapio.buscarProdutoPorId(id_produto)
            if produto_selecionado:
                novo_pedido.adicionarItem(produto_selecionado)
            else:
                print("ID de produto inválido!")
            pausar()
        except ValueError:
            print("Entrada inválida!")
            pausar()


if __name__ == "__main__":

    cardapio_da_loja = Cardapio()
    gerenciador_de_clientes = GerenciadorClientes()
    gerenciador_de_pedidos = GerenciadorPedidos()

    carregar_dados(cardapio_da_loja, gerenciador_de_clientes)
    pausar()

    while True:
        exibir_cabecalho("COFFEE SHOPS TIA ROSA - SISTEMA")
        print("[1] Gerenciar Cardápio")
        print("[2] Gerenciar Clientes")
        print("[3] Registrar Novo Pedido")
        print("[4] Sair")

        escolha = input(">> Escolha uma opção: ")

        if escolha == '1':
            menu_gerenciar_cardapio(cardapio_da_loja)
        elif escolha == '2':
            menu_gerenciar_clientes(gerenciador_de_clientes)
        elif escolha == '3':
            menu_registrar_pedido(cardapio_da_loja, gerenciador_de_clientes, gerenciador_de_pedidos)
        elif escolha == '4':
            salvar_dados(cardapio_da_loja, gerenciador_de_clientes)
            print("Encerrando o sistema. Até logo!")
            break
        else:
            print("Opção inválida! Tente novamente.")
            pausar()