import os




def mostrar_menu(qtd_produtos):
    os.system("cls")
    print("\n---- Menu ----")
    print("1 - Cadastrar produto")
    print("2 - Consultar produto")
    print("0 - Sair")




def cadastrar_produto(produtos):
    nome = input("Nome do produto: ")
    preco = 0
    while True:


        preco = float(input("Preço do produto (maior que zero): "))


        if preco > 0:
            preco = f"{preco:.2f}"
            preco = str(preco)
            preco = preco.replace(".",",")
            break


        else:
            print("Valor insuficiente!")






    produtos.insert(0,(nome, preco))


    print("Produto cadastrado com sucesso!")
    print(f"Total de produtos: {len(produtos)}")
    input("Pressione enter para continuar . . .")
    os.system("cls")




def consultar_produto(produtos):
    if len(produtos) > 0:
        os.system("cls")
        print("------------ Produtos ------------")
        for c in range(0, len(produtos)):
            print(f"{produtos[c][0]:.<24} R$ {produtos[c][1]}")
        input("\nPressione enter para continuar . . .")


    else:
        print("Sem produtos.\n")
        input("Pressione enter para continuar . . .")


produtos = []
continuar = True


while continuar:
    mostrar_menu(len(produtos))
    opcao = input("Escolha uma opção: ")


    if opcao == "1":
        cadastrar_produto(produtos)


    elif opcao == "2":
        consultar_produto(produtos)


    elif opcao == "0":
        continuar = False


    else:
        os.system("cls")
        print("Opção não reconhecida\n.")
        input("Pressione enter para continuar . . .")

