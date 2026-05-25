from atividade8 import entrada_produto, saida_produto
import pytest

# Rodar no prompt de comando: "pytest -s test_atividade8.py"

# (10, 100) -> valor enviado, quantidade em estoque

def test_entrada():
    estoque, resultado = entrada_produto(10, 100)
    assert resultado == "Entrada realizada"
    print(f"Novo estoque: {estoque}")

def test_saida():
    estoque, resultado = saida_produto(10, 100)
    assert resultado == "Saída realizada"
    print(f"Novo estoque: {estoque}")

def test_saida_maior_estoque():
    estoque, resultado = saida_produto(200, 100)
    assert resultado == "Estoque insuficiente!"
    print(resultado)