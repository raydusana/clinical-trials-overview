import plotly.express as px
import streamlit as st

from utils.analysis import yearly_counts
from utils.styling import CHART_COLOR, style_fig


def render():
    df = st.session_state.get("df")
    if df is None:
        st.header("Historical View")
        st.info("Upload a CSV from the sidebar to get started.")
        return

    min_year = int(df["Start_Year"].min())
    max_year = int(df["Start_Year"].max())

    header_col, reset_col = st.columns([5, 1])
    with header_col:
        st.header("Historical View")
    with reset_col:
        st.write("")
        if st.button("Reset filters", width="stretch", key="hist_reset_button"):
            st.session_state.pop("hist_year_range", None)
            st.session_state.pop("hist_completed_only", None)
            st.rerun()

    year_range = st.slider(
        "Year range",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year),
        key="hist_year_range",
    )

    status_only_completed = st.checkbox(
        "Show only Completed trials", value=True, key="hist_completed_only"
    )

    scoped = df[(df["Start_Year"] >= year_range[0]) & (df["Start_Year"] <= year_range[1])]
    counts = yearly_counts(scoped, status_filter="Completed" if status_only_completed else None)

    st.subheader("Trials by Start Year" + (" (Completed)" if status_only_completed else ""))
    fig = px.bar(counts, x="Start_Year", y="Count")
    fig.update_traces(marker_color=CHART_COLOR)
    st.plotly_chart(style_fig(fig), width="stretch")
