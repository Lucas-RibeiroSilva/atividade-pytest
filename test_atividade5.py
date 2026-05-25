from atividade5 import cadastrar_compromisso
import pytest

# Rodar no prompt de comando: "pytest -s test_atividade5.py"

# (True, False, "COnsulta médica") -> Horario disponível, data válida, descrição preenchida = "Compromisso cadastrado"
# (False, False, "Consulta médica") -> Data inválida -> "Data inválida, descrição preenchida = "horário disponível"
# (True, True, "Consulta médica") -> Horário ocupado -> "Horário indisponível", descrição preenchida = "data válida"
# (True, False, "") -> Horário disponível, data válida, descrição vazia -> "Descrição vazia, tem certeza que deseja cadastrar o compromisso sem descrição?"


def test_data_valida():
    resultado = cadastrar_compromisso(True, False, "Consulta médica")
    assert resultado == "Compromisso cadastrado"
    print(resultado)

def test_data_invalida():
    resultado = cadastrar_compromisso(False, False, "Consulta médica")
    assert resultado == "Data inválida!"
    print(resultado)

def test_horario_ocupado():
    resultado = cadastrar_compromisso(True, True, "Consulta médica")
    assert resultado == "Horário indisponível!"
    print(resultado)

def test_descricao_vazia():
    resultado = cadastrar_compromisso(True, False, "")
    assert resultado == "Descrição vazia, tem certeza que deseja cadastrar o compromisso sem descrição?"
    print(resultado)