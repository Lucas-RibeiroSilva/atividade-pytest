from atividade1 import nome_usuario, senha_usuario
import pytest

# Rodar no prompt de comando: "pytest -s test_atividade1.py"

# "Lucas": nome do usuário
# 123: senha do usuário
# resultado: indica se o nome ou senha estão corretos ("correto") ou incorretos ("errado")

def test_nome():
    resultado = nome_usuario("Lucas")
    assert resultado == "correto"
    if resultado == "correto":
        print("Usuário encontrado!!")
    elif resultado == "errado":
        print("Usuário inexistente!!")
    


def test_senha():
    resultado = senha_usuario(123)
    assert resultado == "correto"
    if resultado == "correto":
        print("Login efetado com sucesso!!")
    elif resultado == "errado":
        print("Senha incorreta!!")