def adicionar_quantidade(valor, quantidade):
    if valor >= 0:
        quantidade += valor
        return quantidade, "certo"
    else:
        return "errado"

def remover_quantidade(valor, quantidade):
    if valor >= 0:
        quantidade -= valor
        return quantidade, "certo"
    else:
        return "errado"

def alterar_quantidade(valor, quantidade):
    if valor >= 0:
        quantidade = valor
        return quantidade, "certo"
    else:
        return "errado"