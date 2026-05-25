# valor: quantidade a ser transferida
# saldo: quantidade atual em conta
# conta_destinada: nome da conta para onde o dinheiro será transferido

def transferencia(valor, saldo, conta_destinada):

    if conta_destinada == "Lucas":
        return "Transferência inválida!"

    if valor <= 0:
        return "Valor inválido!"

    if valor > saldo:
        return "Saldo insuficiente!"

    saldo -= valor
    return saldo, "Transferência realizada"