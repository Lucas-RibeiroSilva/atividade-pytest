# vagas: número de vagas disponíveis para matrícula
# turma: nome da turma para a qual o aluno deseja se matricular
# curso: nome do curso para o qual o aluno deseja se matricular

# cursos []: É uma lista com os cursos disponíveis na unidade
# turmas {}: É um dicionário com o nome da turma como chave e o número de vagas disponíveis como valor

def matricula(vagas, turma, curso):

    cursos = ["Enfermagem", "Desenvolvimento de Sistemas", "Administração", "Direito"]
    turmas = { "Turma A": 0, "Turma B": 2, "Turma C": 10}

    if curso not in cursos:
        return "Esse curso não está disponível nesta unidade!"

    if turma in turmas and turmas[turma] == 0:
        return "Turma lotada!"
    
    if turma not in turmas:
        return "Turma não encontrada!"

    if vagas > 0:
        return "Matrícula realizada"

    return "Sem vagas disponíveis!"