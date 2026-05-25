# Nome: nome do usuário
# Telefone: número de telefone do usuário
# Email: endereço de email do usuário
# Cpf: número de CPF do usuário
# Se o nome, telefone, email ou cpf estiverem corretos, a função deve retornar "correto". Se estiverem vazios, deve retornar "vazio". Caso contrário, deve retornar "errado".


def nome_usuario(nome):
    if nome == "Lucas":
        return "correto"
    elif nome == "":
        return "vazio"
    else:
        return "errado"

def cpf_usuario(cpf):
    if len(str(cpf)) == 11:
        return "correto"
    elif len(str(cpf)) == 0:
        return "vazio"
    else:
        return "errado"
    
def email_usuario(email):
    if "@" in email:
        return "correto"
    elif email == "":
        return "vazio"
    else:
        return "errado"

def telefone_usuario(telefone):
    if len(str(telefone)) == 11:
        return "correto"
    elif len(str(telefone)) == 0:
        return "vazio"
    else:
        return "errado"