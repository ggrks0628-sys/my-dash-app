import dash
from dash import dcc, html
import plotly.graph_objects as go

app = dash.Dash(__name__)
server = app.server  # Renderにデプロイする時に必要

app.layout = html.Div([
    html.H1("Hello Dash!"),
    dcc.Graph(
        figure=go.Figure(
            data=[go.Bar(x=["A","B","C"], y=[10,20,15])]
        )
    )
])

if __name__ == "__main__":
    app.run(debug=True)  # ローカルで動かす場合はこれでOK