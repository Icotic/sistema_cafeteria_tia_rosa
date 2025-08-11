import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def exibir_cabecalho(texto: str):
    limpar_tela()
    print("=" * 40)
    print(texto.center(40))
    print("=" * 40)
    print()

def pausar():
    input("\nPressione Enter para continuar...")