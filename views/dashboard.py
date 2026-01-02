import dash
from dash import dcc, html
import plotly.express as px
from controllers.controller import SteamController
from database.database import Database
import pandas as pd
from dash import dcc, html, Input, Output, State

# Inicialização
db = Database()
controller = SteamController(db)

app = dash.Dash(__name__)

# ----- Funções auxiliares -----

def grafico_interesse_tecnologia():
    dados = controller.media_interesse_por_tecnologia()
    df = pd.DataFrame(dados, columns=["Tecnologia", "Interesse Médio"])
    fig = px.bar(df, x="Tecnologia", y="Interesse Médio",
                 title="Interesse Médio por Tecnologia STEAM",
                 color="Tecnologia")
    return fig

def grafico_evolucao():
    dados = controller.evolucao_interesse()
    df = pd.DataFrame(dados, columns=["Etapa", "Interesse Médio"])
    fig = px.line(df, x="Etapa", y="Interesse Médio",
                  title="Evolução do Interesse ao Longo do Projeto",
                  markers=True)
    return fig

def grafico_faixa_etaria():
    dados = controller.interesse_por_faixa()
    df = pd.DataFrame(dados, columns=["Faixa Etária", "Interesse Médio"])
    fig = px.pie(df, names="Faixa Etária", values="Interesse Médio",
                 title="Interesse Médio por Faixa Etária")
    return fig

def grafico_tecnologia_por_faixa():
    cursor = db.connection.cursor()
    cursor.execute("""
        SELECT tecnologia.nome, aluno.faixa_etaria, AVG(participacao.interesse)
        FROM participacao
        JOIN tecnologia ON tecnologia.id = participacao.tecnologia_id
        JOIN aluno ON aluno.id = participacao.aluno_id
        GROUP BY tecnologia.nome, aluno.faixa_etaria
    """)
    dados = cursor.fetchall()

    df = pd.DataFrame(
        dados,
        columns=["Tecnologia", "Faixa Etária", "Interesse Médio"]
    )

    fig = px.bar(
        df,
        x="Tecnologia",
        y="Interesse Médio",
        color="Faixa Etária",
        barmode="group",
        title="Interesse por Tecnologia x Faixa Etária"
    )

    return fig


def listar_tecnologias():
    cursor = db.connection.cursor()
    cursor.execute("SELECT id, nome FROM tecnologia")
    return cursor.fetchall()


# ----- Layout -----

app.layout = html.Div([

    html.H1("STEAM-Insight – Projeto Mais Ciência na Escola",
            style={"textAlign": "center"}),

    html.H2("Adicionar Participação"),

    html.Div([
        dcc.Input(
            id="idade",
            type="number",
            placeholder="Idade do aluno",
            style={"marginRight": "10px"}
        ),

        dcc.Dropdown(
            id="tecnologia",
            options=[
                {"label": nome, "value": tid}
                for tid, nome in listar_tecnologias()
            ],
            placeholder="Tecnologia",
            style={"width": "200px", "marginRight": "10px"}
        ),

        dcc.Dropdown(
            id="etapa",
            options=[
                {"label": "Início", "value": "Início"},
                {"label": "Meio", "value": "Meio"},
                {"label": "Fim", "value": "Fim"}
            ],
            placeholder="Etapa",
            style={"width": "150px", "marginRight": "10px"}
        ),

        dcc.Input(
            id="interesse",
            type="number",
            min=1,
            max=5,
            placeholder="Interesse (1-5)",
            style={"width": "150px"}
        ),

        html.Button("Salvar", id="btn-salvar", n_clicks=0,
                    style={"marginLeft": "10px"})
    ], style={"marginBottom": "30px"}),

    html.Hr(),

    dcc.Graph(id="grafico1"),
    dcc.Graph(id="grafico2"),
    dcc.Graph(id="grafico3"),
    dcc.Graph(id="grafico4")

])

# CallBack

@app.callback(
    Output("grafico1", "figure"),
    Output("grafico2", "figure"),
    Output("grafico3", "figure"),
    Output("grafico4", "figure"),
    Input("btn-salvar", "n_clicks"),
    State("idade", "value"),
    State("tecnologia", "value"),
    State("etapa", "value"),
    State("interesse", "value")
)

def atualizar_dashboard(n_clicks, idade, tecnologia_id, etapa, interesse):

    # Só salva se TODOS os campos estiverem preenchidos
    if n_clicks and idade and tecnologia_id and etapa and interesse:
        if idade <= 12:
            faixa = "10-12"
        elif idade <= 15:
            faixa = "13-15"
        else:
            faixa = "16+"

        if not controller.participacao_existe(idade, tecnologia_id, etapa):
            aluno_id = controller.inserir_aluno(idade, faixa)
            controller.inserir_participacao(
                aluno_id, tecnologia_id, etapa, interesse
            )
            
    return (
        grafico_interesse_tecnologia(),
        grafico_evolucao(),
        grafico_faixa_etaria(),
        grafico_tecnologia_por_faixa()
    )


# Execução
if __name__ == "__main__":
    app.run(debug=True)

