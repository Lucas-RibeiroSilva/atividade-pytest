from atividade4 import emprestar_livro
import pytest

# Rodar no prompt de comando: "pytest -s test_atividade4.py"

# (True, 1, 3) - Livro disponível, aluno solicitou 1 empréstimo, limite de 3 emprestimos
# (False, 1, 3) - Livro indisponível, aluno solicitou com 1 empréstimo, limite de 3 emprestimos
# (True, 3, 3) - Livro disponível, aluno solicitou com 3 empréstimos, limite de 3 emprestimos


def test_livro_disponivel():
    resultado = emprestar_livro(True, 1, 3)
    assert resultado == "Empréstimo realizado"
    print(resultado)

def test_livro_indisponivel():
    resultado = emprestar_livro(False, 1, 3)
    assert resultado == "Livro indisponível!"
    print(resultado)

def test_limite_atingido():
    resultado = emprestar_livro(True, 3, 3)
    assert resultado == "Limite de empréstimos atingido!"
    print(resultado)