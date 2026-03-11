alimentos = []

while True:
    print("\n Sistema de Controle de Calorias")
    print("1 - Adicionar Alimento")
    print("2 - Ver Total de Calorias")
    print("3 - Listar Alimentos")
    print("4 - Sair")
    
    opcao = int(input("\nEscolha uma opção: "))

    if opcao == 1:
        nome = input("Nome do Alimento: ")
        calorias = float(input("Calorias: "))

        alimento = {
            "nome": nome,
            "calorias": calorias
        }

        alimentos.append(alimento)
    
    elif opcao == 2:
        total = 0

        for alimento in alimentos:
            total += alimento["calorias"]

        print(f"\nTotal de calorias consumidas: {total}")

    elif opcao == 3:
        if not alimentos:
            print("\nNenhum alimento cadastrado.")
        
        else:
            print("\nLista de Alimentos:")

            for alimento in alimentos:
                print(f"{alimento['nome']} - {alimento['calorias']} kcal")
    
    elif opcao == 4:
        print("Encerrando programa.")
        break
