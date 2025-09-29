import pandas as pd
import dash
from dash import dcc, html, dash_table, Input, Output

# Load dataset
df = pd.read_csv("tokenscope_dataset.csv")

# Init app
app = dash.Dash(__name__)

# Layout
app.layout = html.Div([
    html.H1("TokenScope Dashboard"),

    # Summary Cards
    html.Div([
        html.Div(id="avg-sentiment", className="card"),
        html.Div(id="total-transactions", className="card"),
        html.Div(id="top-adoption", className="card"),
    ], style={"display": "flex", "gap": "20px", "margin": "20px 0"}),

    # Insights Text
    html.Div(id="insights-text", style={"fontSize": "18px", "margin": "20px 0", "fontWeight": "bold"}),

    # Filters
    html.Label("Filter by Adoption Metric"),
    dcc.RangeSlider(
        id="adoption-filter",
        min=int(df["adoption_metric"].min()),
        max=int(df["adoption_metric"].max()),
        step=1,
        marks={i: str(i) for i in range(0, 101, 20)},
        value=[int(df["adoption_metric"].min()), int(df["adoption_metric"].max())]
    ),

    # Data Table
    dash_table.DataTable(
        id="token-table",
        columns=[{"name": c, "id": c} for c in df.columns],
        page_size=10,
        style_table={'overflowX': 'auto'}
    ),

    # Charts
    dcc.Graph(id="scatter-chart"),
    dcc.Graph(id="bar-chart"),
    dcc.Graph(id="pie-chart"),
])

# Callbacks
@app.callback(
    [Output("token-table", "data"),
     Output("scatter-chart", "figure"),
     Output("bar-chart", "figure"),
     Output("pie-chart", "figure"),
     Output("avg-sentiment", "children"),
     Output("total-transactions", "children"),
     Output("top-adoption", "children"),
     Output("insights-text", "children")],
    [Input("adoption-filter", "value")]
)
def update_dashboard(adoption_range):
    dff = df.copy()

    # Filter by adoption metric
    dff = dff[(dff["adoption_metric"] >= adoption_range[0]) &
              (dff["adoption_metric"] <= adoption_range[1])]

    # Scatter: Price vs Sentiment
    scatter = {
        "data": [{
            "x": dff["price_usd"],
            "y": dff["sentiment"],
            "text": dff["token"],
            "mode": "markers",
        }],
        "layout": {"title": "Price vs Sentiment"}
    }

    # Bar: Top tokens by Volume
    top_vol = dff.nlargest(10, "volume_usd")
    bar = {
        "data": [{
            "x": top_vol["token"],
            "y": top_vol["volume_usd"],
            "type": "bar",
        }],
        "layout": {"title": "Top Tokens by 24h Volume"}
    }

    # Pie: Transactions share
    pie = {
        "data": [{
            "labels": dff["token"],
            "values": dff["transactions"],
            "type": "pie",
        }],
        "layout": {"title": "Transactions Distribution"}
    }

    # Summary stats
    avg_sent = round(dff["sentiment"].mean(), 2) if not dff.empty else 0
    total_tx = int(dff["transactions"].sum()) if not dff.empty else 0
    if not dff.empty:
        top_adopt_row = dff.loc[dff["adoption_metric"].idxmax()]
        top_adopt = f"{top_adopt_row['token']} ({top_adopt_row['adoption_metric']})"
    else:
        top_adopt = "N/A"

    # Insights text
    if not dff.empty:
        avg_sector_sent = round(dff["sentiment"].mean(), 2)
        insights = (
            f"Top token by adoption is **{top_adopt_row['token']}** "
            f"with adoption score {top_adopt_row['adoption_metric']}. "
            f"It has a sentiment of {top_adopt_row['sentiment']}, "
            f"compared to an average sentiment of {avg_sector_sent}."
        )
    else:
        insights = "No data available for selected filters."

    return (
        dff.to_dict("records"),
        scatter,
        bar,
        pie,
        f"📊 Average Sentiment: {avg_sent}",
        f"🔄 Total Transactions: {total_tx}",
        f"⭐ Top Adoption: {top_adopt}",
        insights
    )

server = app.server

if __name__ == "__main__":
    app.run(debug=True)
