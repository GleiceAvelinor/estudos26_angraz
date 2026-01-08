# Desafio de Criação de uma Agenda de Contatos em Python

def adicionar_contato(agenda, nome, telefone):
    agenda[nome] = telefone
    print(f"Contato {nome} adicionado com sucesso.")

def remover_contato(agenda, nome):
    if nome in agenda:
        del agenda[nome]
        print(f"Contato {nome} removido com sucesso.")
    else:
        print(f"Contato {nome} não encontrado.")

def listar_contatos(agenda):
    if agenda:
        print("Contatos na agenda:")
        for nome, telefone in agenda.items():
            print(f"{nome}: {telefone}")
    else:
        print("A agenda está vazia.")
def buscar_contato(agenda, nome):
    if nome in agenda:
        print(f"Contato encontrado: {nome}: {agenda[nome]}")
    else:
        print(f"Contato {nome} não encontrado.")
def main():
    agenda = {}
    while True:
        print("\nMenu da Agenda de Contatos:")
        print("1. Adicionar Contato")
        print("2. Remover Contato")
        print("3. Listar Contatos")
        print("4. Buscar Contato")
        print("5. Sair")
        
        escolha = input("Escolha uma opção (1-5): ")
        
        if escolha == '1':
            nome = input("Digite o nome do contato: ")
            telefone = input("Digite o telefone do contato: ")
            adicionar_contato(agenda, nome, telefone)
        elif escolha == '2':
            nome = input("Digite o nome do contato a ser removido: ")
            remover_contato(agenda, nome)
        elif escolha == '3':
            listar_contatos(agenda)
        elif escolha == '4':
            nome = input("Digite o nome do contato a ser buscado: ")
            buscar_contato(agenda, nome)
        elif escolha == '5':
            print("Saindo da agenda. Até mais!")
            break
        else:
            print("Opção inválida. Por favor, tente novamente.")

if __name__ == "__main__":
    main()
    
    