# disponivel: indica se o livro está disponível para empréstimo (True ou False)
# emprestimos_aluno: número de livros que o aluno já tem emprestados
# limite: número máximo de livros que um aluno pode emprestar

def emprestar_livro(disponivel, emprestimos_aluno, limite):
    if not disponivel:
        return "Livro indisponível!"

    if emprestimos_aluno >= limite:
        return "Limite de empréstimos atingido!"

    return "Empréstimo realizado"