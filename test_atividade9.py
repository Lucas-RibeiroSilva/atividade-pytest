from atividade9 import transferencia
import pytest

# Rodar no prompt de comando: "pytest -s test_atividade9.py"

# (100, 500, "Maria") -> envio 100, saldo 500, conta diferente -> "Transferência realizada", saldo restante 400
# (1000, 500, "Maria") -> envio 1000, saldo 500, conta diferente -> "Saldo insuficiente"
# (-10, 500, "Maria") -> envio -10, saldo 500, conta diferente -> "Valor inválido"
# (0, 500, "Maria") -> envio 0, saldo 500, conta diferente -> "Valor inválido"
# (100, 500, "Lucas") -> envio 100, saldo 500, mesma conta -> "Transferência inválida"

def test_saldo_suficiente():
    saldo, resultado = transferencia(100, 500, "Maria")
    assert resultado == "Transferência realizada"
    print(f"Saldo restante: {saldo}")

def test_saldo_insuficiente():
    resultado = transferencia(1000, 500, "Maria")
    assert resultado == "Saldo insuficiente!"
    print(resultado)

def test_valor_negativo():
    resultado = transferencia(-10, 500, "Maria")
    assert resultado == "Valor inválido!"
    print(resultado)

def test_valor_zero():
    resultado = transferencia(0, 500, "Maria")
    assert resultado == "Valor inválido!"
    print(resultado)

def test_mesma_conta():
    resultado = transferencia(100, 500, "Lucas")
    assert resultado == "Transferência inválida!"
    print(resultado)