# valor: o valor a ser adicionado ao estoque
# quantidade: a quantidade atual de produtos em estoque
# se o valor for negativo, a função deve retornar "errado" e não alterar a quantidade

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