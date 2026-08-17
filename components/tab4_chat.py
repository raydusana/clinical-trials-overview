import streamlit as st

from utils.llm_agent import ask_question, build_data_summary, get_client

EXAMPLE_QUESTIONS = [
    "How many trials started in 2018?",
    "Which phase has the most trials?",
    "Most common condition studied?",
    "Which sponsor ran the most trials?",
]


def render():
    st.header("Question and Answers")

    df = st.session_state.get("df")
    if df is None:
        st.info("Upload a CSV from the sidebar to get started.")
        return

    st.caption(
        "Answers are based on a summary of the dataset (counts by year/phase/status, "
        "totals, top sponsors and conditions), not a live query over every row."
    )

    if "chat_history" not in st.session_state:
        st.session_state["chat_history"] = []

    for msg in st.session_state["chat_history"]:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    st.write("**Try asking:**")
    cols = st.columns(len(EXAMPLE_QUESTIONS))
    example_question = None
    for i, (col, q) in enumerate(zip(cols, EXAMPLE_QUESTIONS)):
        if col.button(q, width="stretch", key=f"example_q_{i}"):
            example_question = q

    typed_question = st.chat_input("Ask a question about the dataset...")
    question = example_question or typed_question

    if question:
        st.session_state["chat_history"].append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.write(question)

        try:
            client = get_client()
            data_summary = build_data_summary(df)
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    answer = ask_question(client, data_summary, st.session_state["chat_history"][:-1], question)
                st.write(answer)
            st.session_state["chat_history"].append({"role": "assistant", "content": answer})
        except RuntimeError as e:
            st.error(str(e))
        except Exception as e:
            st.error(f"Groq API request failed: {e}")
