# visualization/can_space.py
import plotly.graph_objects as go

def draw_can_space(df, nodes):
    fig = go.Figure()
    
    colors = [
        'rgba(255,100,100,0.3)',
        'rgba(100,255,100,0.3)', 
        'rgba(100,100,255,0.3)',
        'rgba(255,255,100,0.3)',
        'rgba(100,255,255,0.3)',
        'rgba(255,100,255,0.3)'
    ]
    
    for i, node in enumerate(nodes):
        fig.add_trace(go.Scatter(
            x=[node.xmin, node.xmax, node.xmax, node.xmin, node.xmin],
            y=[node.ymin, node.ymin, node.ymax, node.ymax, node.ymin],
            fill="toself",
            fillcolor=colors[i % len(colors)],
            line=dict(color="blue", width=2),
            name=f"{node.name} ({len(node.records)})"
        ))
    
    if not df.empty:
        fig.add_trace(go.Scatter(
            x=df["x"], y=df["y"],
            mode="markers",
            marker=dict(size=4, color="black"),
            name="Data"
        ))
    
    fig.update_layout(
        xaxis=dict(range=[0, 100], title="Giá (X)"),
        yaxis=dict(range=[0, 100], title="Đánh giá (Y)"),
        width=600, height=500
    )
    return fig