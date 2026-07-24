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
│   ├── reporters/
│   └── side-headlines.md
├── editorial/
│   ├── CONTINUITY.md
│   ├── STORY_BIBLE.md
│   └── WRITING_GUIDE.md
├── app.py
├── README.md
└── requirements.txt
```

The `editorial/` directory contains spoilers and author-facing continuity. It is
not loaded by the Streamlit app. Side headlines are loaded from Markdown so new
editions can be updated without changing the page layout.

Campaign story updates are published as complete editions by default. See
`editorial/WRITING_GUIDE.md` for the required publication and continuity workflow.
