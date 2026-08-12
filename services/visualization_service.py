import plotly.graph_objects as go
import plotly.io as pio


# -----------------------------
# LINE CHART (for asset prices)
# -----------------------------
def build_price_chart(values, title="Trend"):
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        y=values,
        mode="lines+markers",
        line=dict(width=3)
    ))

    fig.update_layout(
        title=title,
        margin=dict(l=10, r=10, t=30, b=10),
        height=220,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white")
    )

    return pio.to_html(fig, full_html=False)


# -----------------------------
# SMALL KPI BAR CHART
# -----------------------------
def bar_chart(labels, values, title="KPIs"):
    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=labels,
        y=values
    ))

    fig.update_layout(
        title=title,
        height=220,
        margin=dict(l=10, r=10, t=30, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white")
    )

    return pio.to_html(fig, full_html=False)
