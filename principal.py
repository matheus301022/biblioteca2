from acervo import cadastrar, buscar

acervo = []

while True:
    print()
    print("=== BIBLIOTECA ===")
    print("1 - Cadastrar")
    print("2 - Consultar")
    print("3 - Listar")
    print("0 - Sair")
    
    opcao = input("Opcao: ")

    if opcao == "1":
        # Opção 1: Cadastrar
        titulo = input("Titulo: ")
        autor = input("Autor: ")
        ano = int(input("Ano: "))
        cadastrar(acervo, titulo, autor, ano)
        print("Livro cadastrado.")

    elif opcao == "2":
        # Opção 2: Consultar
        procurado = input("Titulo: ")
        achado = buscar(acervo, procurado)
        if achado:
            ano_livro = achado.get("ano", "desconhecido")
            print(f'Autor: {achado["autor"]} | Ano: {ano_livro}')
        else:
            print("Nao esta no acervo.")

    elif opcao == "3":
        # Opção 3: Listar
        if len(acervo) == 0:
            print("Acervo vazio.")
        else:
            for livro in acervo:
                ano_livro = livro.get("ano", "desconhecido")
                print(f'{livro["titulo"]} ({ano_livro}) - {livro["autor"]}')
            print(f"Total: {len(acervo)} livros.")

    elif opcao == "0":
        # Opção 0: Sair
        print("Ate logo.")
        break

    else:
        # Opção inválida
        print("Opcao invalida.")