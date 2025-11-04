# modules/visualizer.py
import plotly.express as px
import plotly.graph_objects as go

def timeseries_plot(df, forecast=None):
    """
    df: prepared df with 'date' and 'cases' and 'cases_ma7'
    forecast: df with 'ds' and 'yhat' etc.
    """
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['date'], y=df['cases'], name='Daily cases', mode='lines+markers'))
    fig.add_trace(go.Scatter(x=df['date'], y=df['cases_ma7'], name='7-day MA', mode='lines'))
    if forecast is not None:
        fig.add_trace(go.Scatter(x=forecast['ds'], y=forecast['yhat'], name='Forecast', mode='lines', line=dict(dash='dash')))
        fig.add_trace(go.Scatter(x=forecast['ds'], y=forecast['yhat_upper'], name='Upper', mode='lines', line=dict(width=0), showlegend=False))
        fig.add_trace(go.Scatter(x=forecast['ds'], y=forecast['yhat_lower'], name='Lower', mode='lines', line=dict(width=0), showlegend=False, fill='tonexty'))
    fig.update_layout(title="Cases: History & Forecast", xaxis_title="Date", yaxis_title="Cases")
    return fig

def bar_top_regions(df_regions, value_col='cases', top_n=10):
    df = df_regions.sort_values(value_col, ascending=False).head(top_n)
    fig = px.bar(df, x='region', y=value_col, title=f"Top {top_n} Regions by {value_col}")
    return fig
