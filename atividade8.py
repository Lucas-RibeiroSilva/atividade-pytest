# valor: quantidade a ser adicionada ou retirada do estoque
# estoque: quantidade atual em estoque

def entrada_produto(valor, estoque):
    if valor >= 0:
        estoque += valor
        return estoque, "Entrada realizada"

    return estoque, "Valor inválido!"


def saida_produto(valor, estoque):
    if valor > estoque:
        return estoque, "Estoque insuficiente!"

    estoque -= valor
    return estoque, "Saída realizada"