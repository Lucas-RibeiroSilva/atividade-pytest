from atividade3 import adicionar_quantidade, remover_quantidade, alterar_quantidade
import pytest

# Rodar no prompt de comando: "pytest -s test_atividade3.py"

# quantidade: a quantidade atual de produtos em estoque
# 10: a quantidade a ser adicionada, removida ou alterada
# resultado: indica se a operação foi realizada com sucesso ("certo") ou se houve um erro ("errado")

def test_adicionar():
    quantidade = 100
    quantidade, resultado = adicionar_quantidade(10, quantidade)
    assert resultado == 'certo'
    if resultado == 'certo':
        if quantidade > 0 and quantidade < 1:
            print(f"Produto adicioando, total: {quantidade} produto!")
        else:
            print(f"Produtos adicionados, total: {quantidade} produtos!")
    else:
        print("Quantidade invalida!")

def test_remover():
    quantidade = 100
    quantidade, resultado = remover_quantidade(10, quantidade)
    assert resultado == 'certo'
    if resultado == 'certo':
        if quantidade > 0 and quantidade < 1:
            print(f"Produto removido, total: {quantidade} produtos!")
        else:
            print(f"Produtos removidos, total: {quantidade} produtos!")
    else:
        print("Quantidade invalida!")

def test_alterar():
    quantidade = 100
    quantidade, resultado = alterar_quantidade(10, quantidade)
    assert resultado == 'certo'
    if resultado == 'certo':
        print(f"Produto alterado, nova quantidade: {quantidade}!")
    else:
        print("Quantidade invalida!")