# HomeHub

A Streamlit web app.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

Then open http://localhost:8501.

## Structure

```
app.py                  # Home page (entry point)
pages/                  # Extra pages, shown in the sidebar
utils/                  # Shared helper code
.streamlit/config.toml  # Theme and server settings
.streamlit/secrets.toml # Secrets (git-ignored; see secrets.toml.example)
```
