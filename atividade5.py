# data_valida: indica se a data do compromisso é válida ou não
# horario_ocupado: indica se o horário do compromisso já está ocupado por outro compromisso
# descricao: a descrição do compromisso, que pode ou não ser vazia

def cadastrar_compromisso(data_valida, horario_ocupado, descricao):

    if not data_valida:
        return "Data inválida!"

    if horario_ocupado:
        return "Horário indisponível!"

    if descricao == "":
        return "Descrição vazia, tem certeza que deseja cadastrar o compromisso sem descrição?"

    return "Compromisso cadastrado"