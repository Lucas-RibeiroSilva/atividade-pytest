from atividade6 import recuperar_senha
import pytest

# Rodar no prompt de comando: "pytest -s test_atividade6.py"

# (123, False) -> Codigo certo, código não expirado -> "Código aceito"
# (124, False) -> Código errado, código não expirado -> "Código inválido"
# (123, True) -> Código certo, código expirado -> "Código expirado"

def test_codigo_correto():
    resultado = recuperar_senha(123, False)
    assert resultado == "Código aceito"
    print(resultado)

def test_codigo_invalido():
    resultado = recuperar_senha(124, False)
    assert resultado == "Código inválido!"
    print(resultado)

def test_codigo_expirado():
    resultado = recuperar_senha(123, True)
    assert resultado == "Código expirado!"
    print(resultado)