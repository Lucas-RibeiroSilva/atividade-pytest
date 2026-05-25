from atividade10 import matricula
import pytest

# Rodar no prompt de comando: "pytest -s test_atividade10.py"

# (10, "Turma B", "Enfermagem") -> vagas disponíveis, turma encontrada, curso disponível -> "Matrícula realizada"
# (0, "Turma A", "Enfermagem") -> vagas esgotadas, turma encontrada, curso disponível -> "Turma lotada"
# (10, "Turma D", "Administração") -> vagas disponíveis, turma não encontrada, curso disponível -> "Turma não encontrada"
# (0, "Turma C", "Desenvolvimento de Sistemas") -> vagas esgotadas, turma encontrada, curso disponível -> "Sem vagas disponíveis"
# (10, "Turma B", "Medicina") -> vagas disponíveis, turma encontrada, curso não disponível -> "Esse curso não está disponível nesta unidade"

def test_turma_disponivel():
    resultado = matricula(10, "Turma B", "Enfermagem")
    assert resultado == "Matrícula realizada"
    print(resultado)

def test_turma_lotada():
    resultado = matricula(0, "Turma A", "Enfermagem")
    assert resultado == "Turma lotada!"
    print(resultado)

def test_turma_nao_encontrada():
    resultado = matricula(10, "Turma D", "Administração")
    assert resultado == "Turma não encontrada!"
    print(resultado)

def test_sem_vagas():
    resultado = matricula(0, "Turma C", "Desenvolvimento de Sistemas")
    assert resultado == "Sem vagas disponíveis!"
    print(resultado)

def test_curso_indisponivel():
    resultado = matricula(10, "Turma B", "Medicina")
    assert resultado == "Esse curso não está disponível nesta unidade!"
    print(resultado)