import pandas as pd


def get_metrics(df: pd.DataFrame) -> dict:
    return {
        "total_trials": len(df),
        "total_participants": int(df["Enrollment"].sum()),
        "total_recruiting": int((df["Status"] == "Recruiting").sum()),
        "total_completed": int((df["Status"] == "Completed").sum()),
    }


def count_by(df: pd.DataFrame, column: str, top_n: int | None = None) -> pd.DataFrame:
    counts = df[column].value_counts().reset_index()
    counts.columns = [column, "Count"]
    if top_n is not None:
        counts = counts.head(top_n)
    return counts


def yearly_counts(df: pd.DataFrame, status_filter: str | None = None) -> pd.DataFrame:
    scoped = df if status_filter is None else df[df["Status"] == status_filter]
    counts = scoped.groupby("Start_Year").size().reset_index(name="Count")
    return counts.sort_values("Start_Year")
