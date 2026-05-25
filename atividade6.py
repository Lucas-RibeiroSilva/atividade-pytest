# codigo: codigo enviado para o email do usuário
# codigo_expirado: booleano indicando se o código expirou ou não

def recuperar_senha(codigo, codigo_expirado):
    if codigo_expirado:
        return "Código expirado!"

    if codigo != 123:
        return "Código inválido!"

    return "Código aceito"