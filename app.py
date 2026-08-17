import streamlit as st
from dotenv import load_dotenv

from components import sidebar, tab2_consolidated, tab3_historical, tab4_chat
from utils.styling import apply_theme

load_dotenv(override=True)

st.set_page_config(page_title="Clinical Trials Overview", layout="wide")
apply_theme()

st.title("Clinical Trials Overview")
st.caption("AERO-BirdsEye clinical trials dataset")

sidebar.render()

tab1, tab2, tab3 = st.tabs(["📊 Overview", "📈 Historical View", "💬 Question and Answers"])

with tab1:
    tab2_consolidated.render()

with tab2:
    tab3_historical.render()

with tab3:
    tab4_chat.render()
