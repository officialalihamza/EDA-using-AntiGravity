import plotly.express as px
import plotly.graph_objects as go

def plot_histogram(df, column, color=None, bins=None):
    fig = px.histogram(df, x=column, color=color, nbins=bins, title=f"Distribution of {column}", template="plotly_white")
    return fig

def plot_box(df, x_col, y_col=None, color=None):
    fig = px.box(df, x=x_col, y=y_col, color=color, title=f"Box Plot of {x_col}", template="plotly_white")
    return fig

def plot_scatter(df, x_col, y_col, color=None, size=None):
    fig = px.scatter(df, x=x_col, y=y_col, color=color, size=size, title=f"{x_col} vs {y_col}", template="plotly_white")
    return fig

def plot_line(df, x_col, y_col, color=None):
    fig = px.line(df, x=x_col, y=y_col, color=color, title=f"Trend of {y_col} over {x_col}", template="plotly_white")
    return fig

def plot_correlation_heatmap(df):
    corr = df.select_dtypes(include=['number']).corr()
    fig = px.imshow(corr, text_auto=True, aspect="auto", title="Correlation Heatmap", color_continuous_scale='RdBu_r')
    return fig
