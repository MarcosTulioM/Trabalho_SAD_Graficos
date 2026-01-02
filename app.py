from database.database import Database
from controllers.controller import SteamController

db = Database()
controller = SteamController(db)

# Tecnologias STEAM
arduino = controller.inserir_tecnologia("Arduino")
impressao3d = controller.inserir_tecnologia("Impressão 3D")
laser = controller.inserir_tecnologia("Corte a Laser")

# Alunos
a1 = controller.inserir_aluno(12, "10-12")
a2 = controller.inserir_aluno(14, "13-15")
a3 = controller.inserir_aluno(17, "16+")

# Participações (Início, Meio, Fim)
controller.inserir_participacao(a1, arduino, "Início", 4)
controller.inserir_participacao(a1, arduino, "Meio", 5)
controller.inserir_participacao(a1, arduino, "Fim", 5)

controller.inserir_participacao(a2, impressao3d, "Início", 3)
controller.inserir_participacao(a2, impressao3d, "Meio", 4)
controller.inserir_participacao(a2, impressao3d, "Fim", 5)

controller.inserir_participacao(a3, laser, "Início", 2)
controller.inserir_participacao(a3, laser, "Meio", 3)
controller.inserir_participacao(a3, laser, "Fim", 4)
