import json

def carregar_dados():
    try:
        with open("pacientes.json", "r") as arquivo:
            dados = json.load(arquivo)

            return dados["pacientes"], dados["proximo_id"]

    except FileNotFoundError:
        return [], 1

def salvar_dados(lista, proximo_id):
    dados = {
        "proximo_id": proximo_id,
        "pacientes": lista
    }

    with open("pacientes.json", "w") as arquivo:
        json.dump(dados, arquivo, indent=4)

def buscar_paciente_por_id(lista, id_busca):
    for paciente in lista:
            if paciente["id"] == id_busca:
                return paciente
    return None
    
def cadastrar_paciente(lista, proximo_id):
    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))

    paciente = {
    "id": proximo_id,
    "nome": nome,
    "idade": idade
    }
    
    lista.append(paciente)
    
    print(f"\nPaciente cadastrado: {nome}, {idade} anos\n")
    
    return proximo_id + 1

def listar_pacientes(lista):
    for paciente in (lista):
            print(f"ID: {paciente['id']} - {paciente['nome']} - {paciente['idade']} anos")

def buscar_paciente(lista):
	
    id_busca = int(input("Digite o ID do paciente: "))

    paciente = buscar_paciente_por_id(lista, id_busca)

    if paciente is None:
        print("\nPaciente não encontrado.\n")

    else:
        print("\n===== PACIENTE =====")
        print(f"ID:    {paciente['id']}")
        print(f"Nome:  {paciente['nome']}")
        print(f"Idade: {paciente['idade']} anos")
        print("====================\n")

def editar_paciente(lista):
    id_busca = int(input("Digite o ID do paciente: "))

    paciente = buscar_paciente_por_id(lista, id_busca)

    if paciente is None:
        print("\nPaciente não encontrado.\n")

    else:
        novo_nome = input("Digite o novo nome: ")
        nova_idade = int(input("Digite a nova idade: "))

        paciente["nome"] = novo_nome
        paciente["idade"] = nova_idade

        print("\nDados atualizados com sucesso!\n")

def remover_paciente(lista):
	id_busca = int(input("Digite o ID do paciente: "))
	paciente = buscar_paciente_por_id(lista, id_busca)
	
	if paciente is None:
		print("\nPaciente não encontrado.\n") 
	else:
		lista.remove(paciente)
		print("\nPaciente removido com sucesso!\n")                        

def mostrar_menu():
    print("=== Patient Management System ===\n")
    print("1 - Cadastrar paciente")
    print("2 - Listar Pacientes")
    print("3 - Sair")
    print("4 - Buscar Paciente")
    print("5 - Editar paciente")
    print("6 - Remover Paciente\n") 

pacientes, proximo_id = carregar_dados()

while True:
    mostrar_menu()

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        proximo_id = cadastrar_paciente(pacientes, proximo_id)
        salvar_dados(pacientes, proximo_id)


    elif opcao == "2":
        listar_pacientes(pacientes)
    
    elif opcao == "3":
        print("você saiu do sistema")
        break
    
    elif opcao == "4":
        buscar_paciente(pacientes)
            
    elif opcao == "5":
        editar_paciente(pacientes)
        salvar_dados(pacientes, proximo_id)
            
    elif opcao == "6":
        remover_paciente(pacientes)
        salvar_dados(pacientes, proximo_id)
				                
    else:
        print("Opção inválida")
