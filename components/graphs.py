"""PhysCalc - Interactive Physics Graphs"""

import numpy as np
import plotly.graph_objects as go
import streamlit as st


def render_line_graph(
    x,
    y,
    title="Physics Graph",
    x_label="X",
    y_label="Y"
):
    """Render a basic interactive line graph."""

    if len(x) != len(y) or len(x) == 0:
        st.warning("Invalid graph data.")
        return

    figure = go.Figure()

    figure.add_trace(
        go.Scatter(
            x=x,
            y=y,
            mode="lines+markers",
            name="Data"
        )
    )

    figure.update_layout(
        title=title,
        xaxis_title=x_label,
        yaxis_title=y_label,
        template="plotly_white",
        hovermode="x unified"
    )

    st.plotly_chart(figure, use_container_width=True)


def render_scatter_graph(
    x,
    y,
    title="Experimental Data",
    x_label="X",
    y_label="Y"
):
    """Render a scatter graph."""

    if len(x) != len(y) or len(x) == 0:
        st.warning("Invalid graph data.")
        return

    figure = go.Figure()

    figure.add_trace(
        go.Scatter(
            x=x,
            y=y,
            mode="markers",
            name="Measurements"
        )
    )

    figure.update_layout(
        title=title,
        xaxis_title=x_label,
        yaxis_title=y_label,
        template="plotly_white"
    )

    st.plotly_chart(figure, use_container_width=True)


def render_function_graph(
    function,
    start=-10,
    end=10,
    points=300,
    title="Function Graph",
    x_label="X",
    y_label="f(X)"
):
    """Plot a supplied numerical function."""

    if points < 2 or end <= start:
        st.error("Invalid graph range.")
        return

    x = np.linspace(start, end, points)

    try:
        y = np.asarray(function(x), dtype=float)

        if y.ndim == 0:
            y = np.full_like(x, float(y))

        y = np.broadcast_to(y, x.shape)

        y = np.where(np.isfinite(y), y, np.nan)

    except (ValueError, TypeError, ArithmeticError):
        st.error("The function could not be evaluated.")
        return

    figure = go.Figure()

    figure.add_trace(
        go.Scatter(
            x=x,
            y=y,
            mode="lines",
            name="Function"
        )
    )

    figure.update_layout(
        title=title,
        xaxis_title=x_label,
        yaxis_title=y_label,
        template="plotly_white"
    )

    st.plotly_chart(figure, use_container_width=True)


def render_physics_graph(
    graph_type="Ohm's Law",
    start=0,
    end=10,
    points=100
):
    """Generate common illustrative Physics graphs."""

    if points < 2 or end <= start:
        st.error("Invalid graph parameters.")
        return

    x = np.linspace(start, end, points)

    graph_type = graph_type.lower()

    if graph_type == "ohm's law":
        y = 2*x
        x_label, y_label = "Current (A)", "Voltage (V)"

    elif graph_type == "kinetic energy":
        y = 0.5*x**2
        x_label, y_label = "Velocity (m/s)", "Kinetic Energy (J)"

    elif graph_type == "capacitor charge":
        y = 2*x
        x_label, y_label = "Voltage (V)", "Charge (C)"

    elif graph_type == "radioactive decay":
        y = 100*np.exp(-x)
        x_label, y_label = "Time", "Remaining quantity (%)"

    elif graph_type == "lens power":
        safe_x = np.where(x == 0, np.nan, x)
        y = 1/safe_x
        x_label, y_label = "Focal length (m)", "Power (D)"

    else:
        st.error("Unknown graph type.")
        return

    render_line_graph(
        x,
        y,
        title=graph_type.title(),
        x_label=x_label,
        y_label=y_label
    )


def render_graph_controls():
    """Interactive controls for illustrative physics graphs."""

    st.subheader("Physics Graph Explorer")

    graph_type = st.selectbox(
        "Choose a graph",
        [
            "Ohm's Law",
            "Kinetic Energy",
            "Capacitor Charge",
            "Radioactive Decay",
            "Lens Power"
        ]
    )

    start, end = st.slider(
        "Graph range",
        min_value=-10.0,
        max_value=100.0,
        value=(0.0, 10.0)
    )

    points = st.slider(
        "Number of points",
        min_value=20,
        max_value=500,
        value=100
    )

    render_physics_graph(
        graph_type,
        start,
        end,
        points
    )