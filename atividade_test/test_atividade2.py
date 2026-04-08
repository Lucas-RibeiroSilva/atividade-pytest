from atividade2 import nome_usuario, telefone_usuario, email_usuario, cpf_usuario
import pytest


def test_nome():
    resultado = nome_usuario("Lucas")
    assert resultado == "correto"
    if resultado == "correto":
        print("Usuário encontrado!")
    elif resultado == "vazio":
        print("Usuário está vazio!")
    else:
        print("Usuário não encontrado")

def test_cpf():
    resultado = cpf_usuario(12345678910)
    assert resultado == "correto"
    if resultado == "correto":
        print("CPF encontrado!")
    elif resultado == "vazio":
        print("CPF está vazio!")
    else:
        print("CPF não encontrado")

def test_email():
    resultado = email_usuario("Lucas@gmail.com")
    assert resultado == "correto"
    if resultado == "correto":
        print("Email encontrado!")
    elif resultado == "vazio":
        print("Email está vazio!")
    else:
        print("Email não encontrado")


def test_telefone():
    resultado = telefone_usuario(41912345678)
    assert resultado == "correto"
    if resultado == "correto":
        print("Telefone encontrado!")
    elif resultado == "vazio":
        print("Telefone está vazio!")
    else:
        print("Telefone não encontrado")
