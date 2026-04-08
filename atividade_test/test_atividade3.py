from atividade3 import adicionar_quantidade, remover_quantidade, alterar_quantidade
import pytest
def test_adicionar():
    quantidade = 100 # Quantidade pré-definida de produtos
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
    quantidade = 100 # Quantidade pré-definida de produtos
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
    quantidade = 100 # Quantidade pré-definida de produtos
    quantidade, resultado = alterar_quantidade(10, quantidade)
    assert resultado == 'certo'
    if resultado == 'certo':
        print(f"Produto alterado, nova quantidade: {quantidade}!")
    else:
        print("Quantidade invalida!")