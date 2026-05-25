# n1: primeira nota do aluno
# n2: segunda nota do aluno
# media: média das duas notas

def calcular_media(n1, n2):

    if n1 == "" or n2 == "":
        return 0, "Campos não preenchidos!"

    if n1 < 0 or n1 > 10 or n2 < 0 or n2 > 10:
        return "Erro", "Notas inválidas!"

    media = (n1 + n2) / 2

    if media >= 7:
        return media, "Aluno aprovado!"
    else:
        return media, "Aluno reprovado!"