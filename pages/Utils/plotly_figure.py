import pandas_ta as pta
import plotly.graph_objects as go
import datetime
import dateutil

def plotly_table(dataframe):
    headerColor = "grey"
    rowEvenColor = "white"
    rowOddColor = "whitesmoke"

    fig = go.Figure(data=[go.Table(
        header=dict(
            values=[f"{col}" for col in dataframe.columns],
            line_color="white",
            fill_color=headerColor,
            align="center",
            font=dict(color="white", size=15, height=25),
        ),
        cells=dict(
            values=[dataframe[col] for col in dataframe.columns],
            fill_color=[rowOddColor, rowEvenColor],
            align="center",
            font=dict(color="black", size=15),
        )
    )])

    fig.update_layout(
        height=400,
        margin=dict(l=0, r=0, t=0, b=0),
    )
    return fig