import sqlite3

class Database:
    def __init__(self, db_name="steam_insight.db"):
        self.connection = sqlite3.connect(db_name, check_same_thread=False)
        self.create_tables()

    def create_tables(self):
        cursor = self.connection.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS aluno (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            idade INTEGER,
            faixa_etaria TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS tecnologia (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS participacao (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            aluno_id INTEGER,
            tecnologia_id INTEGER,
            etapa TEXT,
            interesse INTEGER,
            FOREIGN KEY(aluno_id) REFERENCES aluno(id),
            FOREIGN KEY(tecnologia_id) REFERENCES tecnologia(id)
        )
        """)

        self.connection.commit()
