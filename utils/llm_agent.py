import os

import pandas as pd
from groq import Groq

MODEL = "llama-3.1-8b-instant"


def get_client() -> Groq:
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY not found. Check your .env file.")
    return Groq(api_key=api_key)


def build_data_summary(df: pd.DataFrame) -> str:
    phase_counts = df["Phase"].value_counts().to_dict()
    status_counts = df["Status"].value_counts().to_dict()
    top_sponsors = df["Sponsor"].value_counts().head(10).to_dict()
    top_conditions = df["Condition"].value_counts().head(10).to_dict()
    year_counts = df["Start_Year"].value_counts().sort_index().to_dict()
    year_counts = {int(year): int(count) for year, count in year_counts.items()}

    return f"""Dataset: clinical trials, {len(df):,} total trials.
Columns: {', '.join(df.columns)}
Year range: {int(df['Start_Year'].min())}-{int(df['Start_Year'].max())}
Total participants (sum of Enrollment): {int(df['Enrollment'].sum()):,}
Trial counts by Phase: {phase_counts}
Trial counts by Status: {status_counts}
Trial counts by Start_Year: {year_counts}
Top 10 Sponsors by trial count: {top_sponsors}
Top 10 Conditions by trial count: {top_conditions}
"""


def ask_question(client: Groq, data_summary: str, history: list, question: str) -> str:
    system_prompt = (
        "You are a clinical trial data analyst assistant. Answer questions using "
        "only the dataset summary below. The summary includes exact breakdowns "
        "(e.g. trial counts per year, per phase, per status) as Python dicts — "
        "look up the precise value from those dicts rather than estimating. If the "
        "summary genuinely doesn't contain enough detail to answer, say so rather "
        "than guessing.\n\n"
        f"{data_summary}"
    )

    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(history)
    messages.append({"role": "user", "content": question})

    response = client.chat.completions.create(model=MODEL, messages=messages)
    return response.choices[0].message.content
