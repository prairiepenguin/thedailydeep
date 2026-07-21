# The Daily Deep

A standalone Streamlit prototype for Waterdeep's semi-newsworthy, semi-tabloid
newspaper. It does not share code or data with the DM Party Console.

## Run locally

```bash
cd /home/jacob/homebrewery-streamlit-demo
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/streamlit run app.py
```

The decorative Google fonts currently load from the internet. When unavailable,
the app falls back to Georgia and the configured system serif font.

## Project structure

```text
homebrewery-streamlit-demo/
├── .streamlit/
│   └── config.toml
├── assets/
│   ├── fonts/
│   └── images/
├── content/
│   ├── articles/
│   └── reporters/
├── app.py
├── README.md
└── requirements.txt
```
