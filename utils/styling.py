import streamlit as st

INK = "#111827"
INK_SECONDARY = "#4b5563"
INK_MUTED = "#9ca3af"
GRIDLINE = "#e5e7eb"
BASELINE = "#c3c2b7"
ACCENT = "#2a78d6"
ACCENT_DARK = "#1d4e89"
CHART_COLOR = "#0d9488"
CARD_BORDER = "rgba(17,24,39,0.08)"

FONT_STACK = "'Inter', -apple-system, 'Segoe UI', system-ui, sans-serif"

PLOTLY_LAYOUT = dict(
    font=dict(family=FONT_STACK, color=INK_SECONDARY, size=13),
    margin=dict(l=10, r=10, t=10, b=10),
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    xaxis=dict(showgrid=False, linecolor=BASELINE, tickfont=dict(color=INK_MUTED)),
    yaxis=dict(showgrid=True, gridcolor=GRIDLINE, linecolor=BASELINE, tickfont=dict(color=INK_MUTED)),
    hoverlabel=dict(bgcolor="white", font=dict(family=FONT_STACK)),
)


def apply_theme():
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        [data-testid="stMarkdownContainer"],
        [data-testid="stCaptionContainer"],
        [data-testid="stMarkdownContainer"] p,
        [data-testid="stMarkdownContainer"] li {{
            font-family: {FONT_STACK};
        }}

        [data-testid="stMarkdownContainer"] h1,
        [data-testid="stMarkdownContainer"] h2,
        [data-testid="stMarkdownContainer"] h3 {{
            font-family: {FONT_STACK};
            color: {INK};
            letter-spacing: -0.01em;
        }}

        [data-testid="stMarkdownContainer"] h1 {{
            font-weight: 800;
            font-size: 2.1rem;
        }}

        [data-testid="stMarkdownContainer"] h2 {{
            font-weight: 700;
            font-size: 1.4rem;
            padding-bottom: 0.5rem;
            border-bottom: 3px solid {ACCENT};
            display: inline-block;
            margin-bottom: 0.75rem;
        }}

        [data-testid="stMarkdownContainer"] h3 {{
            font-weight: 600;
            font-size: 1.05rem;
            color: {INK_SECONDARY};
        }}

        [data-testid="stCaptionContainer"] {{
            color: {INK_MUTED};
        }}

        .block-container {{
            padding-top: 2.5rem;
            padding-bottom: 2rem;
        }}

        [data-testid="stSidebar"] {{
            border-right: 1px solid {CARD_BORDER};
        }}

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2 {{
            border-bottom: none;
            font-size: 1.1rem;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: {INK_SECONDARY};
        }}

        [data-testid="stMetric"] {{
            background: white;
            border: 1px solid {CARD_BORDER};
            border-radius: 10px;
            padding: 1rem 1.1rem;
            box-shadow: 0 1px 3px rgba(17,24,39,0.06);
        }}

        [data-testid="stMetricLabel"] {{
            color: {INK_SECONDARY};
            font-weight: 500;
        }}

        [data-testid="stMetricValue"] {{
            color: {INK};
            font-weight: 700;
            font-size: 1.6rem;
        }}

        .stTabs [data-baseweb="tab-list"] {{
            gap: 4px;
            border-bottom: 1px solid {GRIDLINE};
        }}

        .stTabs [data-baseweb="tab"] {{
            font-family: {FONT_STACK};
            font-weight: 500;
            color: {INK_SECONDARY};
            padding: 0.6rem 1.1rem;
        }}

        .stTabs [aria-selected="true"] {{
            color: {ACCENT_DARK};
            font-weight: 700;
        }}

        [data-testid="stDataFrame"] {{
            border: 1px solid {CARD_BORDER};
            border-radius: 8px;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def style_fig(fig):
    fig.update_layout(**PLOTLY_LAYOUT)
    return fig
