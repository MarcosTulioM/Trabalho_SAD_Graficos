import sqlite3

class SteamController:
    def __init__(self, db):
        self.db = db
        self.conn = db.connection
    
    def participacao_existe(self, idade, tecnologia_id, etapa):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT COUNT(*)
            FROM participacao
            JOIN aluno ON aluno.id = participacao.aluno_id
            WHERE aluno.idade = ?
            AND participacao.tecnologia_id = ?
            AND participacao.etapa = ?
        """, (idade, tecnologia_id, etapa))
        return cursor.fetchone()[0] > 0


    # Inserir aluno
    def inserir_aluno(self, idade, faixa_etaria):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO aluno (idade, faixa_etaria) VALUES (?, ?)",
            (idade, faixa_etaria)
        )
        self.conn.commit()
        return cursor.lastrowid

    # Inserir tecnologia
    def inserir_tecnologia(self, nome):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO tecnologia (nome) VALUES (?)",
            (nome,)
        )
        self.conn.commit()
        return cursor.lastrowid

    # Inserir participação
    def inserir_participacao(self, aluno_id, tecnologia_id, etapa, interesse):
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO participacao (aluno_id, tecnologia_id, etapa, interesse)
            VALUES (?, ?, ?, ?)
        """, (aluno_id, tecnologia_id, etapa, interesse))
        self.conn.commit()

    # Média de interesse por tecnologia
    def media_interesse_por_tecnologia(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT tecnologia.nome, AVG(participacao.interesse)
            FROM participacao
            JOIN tecnologia ON tecnologia.id = participacao.tecnologia_id
            GROUP BY tecnologia.nome
        """)
        return cursor.fetchall()

    # Evolução do interesse (Início, Meio, Fim)
    def evolucao_interesse(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT etapa, AVG(interesse)
            FROM participacao
            GROUP BY etapa
            ORDER BY etapa
        """)
        return cursor.fetchall()

    # Interesse por faixa etária
    def interesse_por_faixa(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT aluno.faixa_etaria, AVG(participacao.interesse)
            FROM participacao
            JOIN aluno ON aluno.id = participacao.aluno_id
            GROUP BY aluno.faixa_etaria
        """)
        return cursor.fetchall()
