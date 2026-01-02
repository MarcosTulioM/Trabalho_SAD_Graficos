class Participacao:
    def __init__(self, aluno_id, tecnologia_id, etapa, interesse):
        self.aluno_id = aluno_id
        self.tecnologia_id = tecnologia_id
        self.etapa = etapa          # Início, Meio, Fim
        self.interesse = interesse  # 1 a 5
