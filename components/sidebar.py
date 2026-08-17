import os

import streamlit as st

from utils.data_processing import load_csv, paginate


def render():
    groq_key = os.environ.get("GROQ_API_KEY")
    if groq_key:
        st.sidebar.caption(f"Groq key loaded: `{groq_key[:8]}...`")
    else:
        st.sidebar.caption("⚠️ No Groq key found in environment")

    st.sidebar.header("Dataset")

    uploaded_file = st.sidebar.file_uploader("Upload clinical trial CSV", type=["csv"])

    if uploaded_file is not None:
        try:
            df = load_csv(uploaded_file)
        except ValueError as e:
            st.sidebar.error(str(e))
            return
        st.session_state["df"] = df
        st.sidebar.success(f"Loaded {len(df):,} rows.")

    df = st.session_state.get("df")
    if df is None:
        st.sidebar.info("Upload a CSV to get started.")
        return

    st.sidebar.caption(f"{len(df):,} trials · {len(df.columns)} columns")

    with st.sidebar.expander("View raw data"):
        if "sidebar_page" not in st.session_state:
            st.session_state["sidebar_page"] = 1

        page_df, current_page, total_pages = paginate(df, st.session_state["sidebar_page"])

        col1, col2, col3 = st.columns([1, 2, 1])
        with col1:
            if st.button("Prev", disabled=current_page <= 1, key="sidebar_prev"):
                st.session_state["sidebar_page"] = current_page - 1
                st.rerun()
        with col2:
            st.markdown(
                f"<div style='text-align:center;font-size:0.8rem'>Page {current_page} of {total_pages}</div>",
                unsafe_allow_html=True,
            )
        with col3:
            if st.button("Next", disabled=current_page >= total_pages, key="sidebar_next"):
                st.session_state["sidebar_page"] = current_page + 1
                st.rerun()

        st.dataframe(page_df, width="stretch", height=250)
