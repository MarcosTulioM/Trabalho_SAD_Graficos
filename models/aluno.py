class Aluno:
    def __init__(self, idade):
        self.idade = idade
        self.faixa_etaria = self.definir_faixa()

    def definir_faixa(self):
        if self.idade <= 12:
            return "10-12"
        elif self.idade <= 15:
            return "13-15"
        else:
            return "16+"
