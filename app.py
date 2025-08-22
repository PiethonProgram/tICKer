import pandas as pd
from dash import Dash, html, dash_table, dcc
import plotly.express as px
import dotenv

df = pd.read_csv('data/nvda_1m.csv')

app = Dash(__name__)
app.layout = html.Div([
    html.H2("NVDA – Last 1 Month"),
    dash_table.DataTable(
        data=df.to_dict("records"),
        columns=[{"name": c, "id": c} for c in df.columns],
        page_size=10
    ),
    dcc.Graph(
        id="nvda-line",
        figure=px.line(df, x="Date", y="Close", title="NVDA Price (1M)")
    )
])

if __name__ == "__main__" : 
    app.run(debug=True)
