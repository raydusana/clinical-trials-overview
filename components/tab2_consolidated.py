import plotly.express as px
import streamlit as st

from utils.analysis import count_by, get_metrics
from utils.styling import CHART_COLOR, style_fig


def _bar(df, x, y, orientation="v"):
    fig = px.bar(df, x=x, y=y, orientation=orientation)
    fig.update_traces(marker_color=CHART_COLOR)
    return style_fig(fig)


def render():
    st.header("Overview")

    df = st.session_state.get("df")
    if df is None:
        st.info("Upload a CSV from the sidebar to get started.")
        return

    metrics = get_metrics(df)
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Trials", f"{metrics['total_trials']:,}")
    col2.metric("Total Participants", f"{metrics['total_participants']:,}")
    col3.metric("Total Trials Recruiting", f"{metrics['total_recruiting']:,}")
    col4.metric("Total Trials Completed", f"{metrics['total_completed']:,}")

    st.write("")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Trials by Phase")
        phase_counts = count_by(df, "Phase")
        st.plotly_chart(_bar(phase_counts, "Phase", "Count"), width="stretch")

    with col2:
        st.subheader("Trials by Status")
        status_counts = count_by(df, "Status")
        st.plotly_chart(_bar(status_counts, "Status", "Count"), width="stretch")

    st.subheader("Top 10 Sponsors by Trial Count")
    sponsor_counts = count_by(df, "Sponsor", top_n=10).sort_values("Count")
    st.plotly_chart(_bar(sponsor_counts, "Count", "Sponsor", orientation="h"), width="stretch")
