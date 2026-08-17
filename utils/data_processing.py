import pandas as pd

EXPECTED_COLUMNS = [
    "NCT",
    "Sponsor",
    "Title",
    "Summary",
    "Start_Year",
    "Start_Month",
    "Phase",
    "Enrollment",
    "Status",
    "Condition",
]


def load_csv(uploaded_file) -> pd.DataFrame:
    df = pd.read_csv(uploaded_file)

    if "index" in df.columns:
        df = df.drop(columns=["index"])

    missing = [col for col in EXPECTED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"CSV is missing expected columns: {', '.join(missing)}")

    return df


def paginate(df: pd.DataFrame, page: int, page_size: int = 10):
    total_rows = len(df)
    total_pages = max(1, -(-total_rows // page_size))
    page = max(1, min(page, total_pages))

    start = (page - 1) * page_size
    end = start + page_size
    return df.iloc[start:end], page, total_pages
