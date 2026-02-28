estoque = []


def buscar_produto_por_codigo(codigo):
    for produto in estoque:
        if produto["codigo"] == codigo:
            return produto
    return None


def cadastrar_produto():
    print("\n=== Cadastro de Produto ===")

    codigo = input("Código: ")

    if buscar_produto_por_codigo(codigo):
        print("Erro: Produto já cadastrado.")
        return

    nome = input("Nome: ")

    try:
        preco = float(input("Preço: ").replace(",", "."))
        quantidade = int(input("Quantidade: "))

        if preco < 0 or quantidade < 0:
            print("Erro: Valores não podem ser negativos.")
            return

    except ValueError:
        print("Erro: Digite valores numéricos válidos.")
        return

    produto = {
        "codigo": codigo,
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade
    }

    estoque.append(produto)
    print("Produto cadastrado com sucesso!")


def listar_produtos():
    print("\n=== Lista de Produtos ===")

    if not estoque:
        print("Estoque vazio.")
        return

    for produto in estoque:
        print(f"""
Código: {produto['codigo']}
Nome: {produto['nome']}
Preço: R$ {produto['preco']:.2f}
Quantidade: {produto['quantidade']}
--------------------------
""")


def remover_produto():
    print("\n=== Remover Produto ===")

    codigo = input("Digite o código do produto: ")
    produto = buscar_produto_por_codigo(codigo)

    if not produto:
        print("Produto não encontrado.")
        return

    estoque.remove(produto)
    print("Produto removido com sucesso!")


def calcular_total_produtos():
    total = sum(produto["quantidade"] for produto in estoque)
    print(f"\nTotal de itens no estoque: {total}")


def menu():
    while True:
        print("""
=== SISTEMA DE CONTROLE DE ESTOQUE ===
1 - Cadastrar Produto
2 - Listar Produtos
3 - Buscar Produto
4 - Remover Produto
5 - Calcular Total
6 - Sair
""")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            codigo = input("Digite o código: ")
            produto = buscar_produto_por_codigo(codigo)
            if produto:
                print(produto)
            else:
                print("Produto não encontrado.")
        elif opcao == "4":
            remover_produto()
        elif opcao == "5":
            calcular_total_produtos()
        elif opcao == "6":
            print("Encerrando sistema...")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()
