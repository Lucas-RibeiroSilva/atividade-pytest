from atividade7 import calcular_media
import pytest

# Rodar no prompt de comando: "pytest -s test_atividade7.py"

# (nota1, nota2)
# (8, 6) -> Média: 7, Mensagem: "Aluno aprovado!"
# (10, 10) -> Média: 10, Mensagem: "Aluno aprovado!"
# (0, 0) -> Média: 0, Mensagem: "Aluno reprovado!"
# (-1, 11) -> Média: 0, Mensagem: "Notas inválidas"
# ("", "") -> Média: 0, Mensagem: "Campos não preenchidos"

def test_notas_normais():
    media, mensagem = calcular_media(8, 6)
    assert media == 7
    print(f"Média: {media}, Mensagem: {mensagem}")

def test_notas_maximas():
    media, mensagem = calcular_media(10, 10)
    assert media == 10
    print(f"Média: {media}, Mensagem: {mensagem}")

def test_notas_minimas():
    media, mensagem = calcular_media(0, 0)
    assert media == 0
    print(f"Média: {media}, Mensagem: {mensagem}")  

def test_notas_invalidas():
    media, mensagem = calcular_media(-1, 11)
    assert mensagem == "Notas inválidas!"
    print(f"Média: {media}, Mensagem: {mensagem}")

def test_campos_vazios():
    media, mensagem = calcular_media("", "")
    assert mensagem == "Campos não preenchidos!"
    print(f"Média: {media}, Mensagem: {mensagem}")