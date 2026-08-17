# Project Notes

## Overview

A learning/POC project ("vibe coding" exercise) to explore building an AI-assisted
Streamlit data app with the help of an AI coding assistant. The app, **Clinical
Trials Overview**, lets a user upload a clinical trials CSV and explore it through
charts, filters, and a chat interface backed by Groq's LLM API.

## Dataset

`AERO-BirdsEye-Data.csv` — 13,748 clinical trial records with columns: `NCT`,
`Sponsor`, `Title`, `Summary`, `Start_Year`, `Start_Month`, `Phase`, `Enrollment`,
`Status`, `Condition`.

## Prompts used during vibe coding

Roughly in order:

1. "Review the project doc, assume I'm a newbie, plan accordingly" — kicked off a
   planning pass (Streamlit + Python environment setup, 4-tab structure, Groq for
   the chat feature).
2. "Let's go ahead now" — built out Phase 0–5: venv/deps setup, sidebar/tab
   structure, upload + pagination, metric cards, Phase/Status/Sponsor charts,
   year-filtered historical chart, Groq-powered chat.
3. "Change the title, make fonts/colors more professional, any other
   enhancements, chat is broken (401 error)" — redesign pass: custom theme,
   moved upload to the sidebar, restyled charts and metric cards, diagnosed the
   auth error (wrong API key format).
4. "Numbers not fitting the header not professional the chat gives no useful
   info for a simple year question" — fixed metric card font size, rewrote the
   CSS to target Streamlit's stable selectors instead of overly broad ones, and
   fixed the real chat bug (the data summary sent to the LLM never included a
   per-year breakdown).
5. "Upload button text overlaps, suggested questions aren't clickable, rename
   tabs, change chart color" — traced the button overlap to overly broad CSS
   breaking the file uploader's native input overlay, turned static suggestions
   into real clickable buttons, renamed tabs, swapped chart color to teal.
6. "Metric font still too big, add a reset filters button, suggestions
   disappear after one question, still getting a 401" — added a reset button
   with explicit widget keys, made suggestions persist, and found that
   `load_dotenv()` doesn't override an already-set env var — so editing `.env`
   after the server started silently had no effect until a full restart.
7. "Still 401" — added a visible (masked) API key diagnostic in the sidebar so
   key issues are verifiable at a glance instead of guessed at.

## Iterations tried

- **Layout**: started as 4 equal tabs (including a dedicated upload tab) → moved
  upload to the sidebar with a collapsible raw-data preview, main area narrowed
  to 3 focused tabs.
- **Styling**: default Streamlit look → custom theme + injected CSS. First CSS
  pass was too broad (`div` selectors with `!important`) and broke the file
  uploader's native input; second pass scoped rules to Streamlit's
  `data-testid` attributes instead.
- **Chat context**: initially summarized the dataset with only phase/status
  counts and a year *range* — this silently made "how many trials in year X"
  unanswerable. Fixed by including full per-year, per-condition breakdowns in
  the LLM's context.
- **Chart color**: default Plotly blue → an accent blue (matching the theme) →
  final deep teal, chosen for a more "clinical/professional" feel.

## Learnings / observations

- **Env var precedence bites in long-running processes.** `python-dotenv`'s
  `load_dotenv()` only sets a variable if it's not already in `os.environ`. In a
  Streamlit app the server process stays alive across reruns, so editing `.env`
  after the server started had no effect — `override=True` was needed.
- **Broad CSS overrides are risky in Streamlit.** Targeting generic tags
  (`div`, `p`) with `!important` can break internal widget rendering (the file
  uploader's hidden native input) that depends on precise sizing. Scoping to
  Streamlit's documented `data-testid` attributes is safer and more stable
  across versions.
- **An LLM chat feature is only as good as its context.** The chat "not giving
  useful answers" symptom looked like a prompting problem but was a data
  problem — the summary handed to the model was missing the exact figures
  needed to answer the question asked.
- **Groq vs. Grok (xAI) naming collision** caused two separate authentication
  bugs in this session — worth double-checking key prefixes (`gsk_...` for
  Groq) when copying credentials between similarly-named services.
