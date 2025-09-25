class Cadastro:
    def __init__(self, nome, nascimento, telefone, email):
        self.nome = nome
        self.nascimento = nascimento
        self.telefone = telefone
        self.email = email
    
contato1 = Cadastro("Junio Ribeiro Silva", "29/11/1975", "(82)1122-4466","junioRsilva@email.com")
contato2 = Cadastro("Aline Maria Costa", "13/03/1991", "(19)8899-6677", "maline@email.com")
contato3 = Cadastro("Jão Flavio Barreto", "07/05/1987", "(87)7722-0011", "flaviob@email.com")

print(contato1.nome, contato1.telefone)
print(contato2.nome, contato2.nascimento)
print(contato3.nome, contato3.email)


def listar_contatos(agenda): 
    for c in agenda:
        print("Nome: ", c.nome)
        print("Nascimento: ", c.nascimento)
        print("Telefone: ", c.telefone)
        print("Email: ", c.email) 
        print("-----------------------")

agenda = [] 

agenda.append(contato1)
agenda.append(contato2)
agenda.append(contato3) 

listar_contatos(agenda)

def cadastrar_contato(agenda):
    nome = input("Nome: ")
    nascimento = input("Data de nascimento: ")
    telefone = input("Telefone: ")
    email = input("Email: ")
    
    novo_contato = Cadastro(nome, nascimento, telefone, email)
    agenda.append(novo_contato)
    print("Cadastro efetuado") 

while True:
    print("\n---- Agenda de contatos -----")
    print("1 - listar contatos")
    print("2- cadastrar contato")
    print("3 - sair")

    opcao = input (" Escolha uma opção: ")
    if opcao == "1":
        listar_contatos(agenda)
    elif opcao == "2":
        cadastrar_contato(agenda)
    elif opcao == "3":
        print("saindo")
        break
    else:
        print("opção invalida, tete novamente")
