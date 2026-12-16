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

## Hosted on [Streamlit Cloud](https://streamlit.io/cloud).

To deploy app merge your code to the main branch and push to GitHub.
The app should be automatically deployed to Streamlit Cloud. You can also manually deploy the app by following the instructions [here](https://docs.streamlit.io/streamlit-cloud/get-started/deploy-an-app).

This is the URL of the deployed app: [https://yanu-homeapp.streamlit.app/](https://yanu-homeapp.streamlit.app/)
No newline at end of file