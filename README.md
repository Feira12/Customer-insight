# Customer Insight — Streamlit Edition

Customer Insight is a customer analytics workspace built with Streamlit.

## Run locally

```bash
python -m venv .venv
```

Activate the environment, then install dependencies:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown in the terminal (usually `http://localhost:8501`).

## Deploy to Streamlit Community Cloud

1. Create a new GitHub repository, for example `customer-insight`.
2. Upload all files in this project to the repository root (`app.py`, `requirements.txt`, `README.md`, `.gitignore`).
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Select **Create app**, choose the repository and branch, and set **Main file path** to `app.py`.
5. Deploy.

## Current implementation

- Streamlit-native left sidebar navigation.
- Overview as the landing page.
- Light/Dark appearance toggle.
- English/Indonesian language toggle.
- Project team identity at the bottom of the sidebar.
- CSV upload, preview, basic numeric summaries, and CSV download.
- Responsive Streamlit layout.

## Development status

This is the Streamlit conversion of the initial Flask interface. K-Means execution, advanced segmentation experiments, detailed segment analysis, PDF exports, and rule-based marketing recommendations remain planned for subsequent development. Metrics are calculated from the uploaded dataset; no example values are fabricated.

## Data note

The app currently keeps the uploaded dataset in Streamlit session state. On Streamlit Community Cloud, this is temporary session storage and should not be treated as permanent storage. Add a persistent database or object storage before using it as a multi-user production system.
