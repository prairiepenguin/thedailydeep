from __future__ import annotations

from pathlib import Path
import re

import streamlit as st


ROOT = Path(__file__).resolve().parent
MASTHEAD = ROOT / "assets" / "images" / "daily-deep-masthead.png"
LEAD_STORY = ROOT / "content" / "articles" / "the-haunted-green-isles-run.md"
SIDE_HEADLINES = ROOT / "content" / "side-headlines.md"


def load_sections(path: Path) -> list[dict[str, str]]:
    """Load small Markdown stories separated by level-two headings."""
    text = path.read_text(encoding="utf-8")
    sections: list[dict[str, str]] = []
    for chunk in re.split(r"(?m)^## ", text)[1:]:
        title, _, body = chunk.partition("\n")
        fields: dict[str, str] = {"title": title.strip()}
        copy: list[str] = []
        for line in body.strip().splitlines():
            match = re.match(r"^\*\*(.+?):\*\*\s*(.*)$", line)
            if match and match.group(1).lower() in {"section", "label", "reporter"}:
                fields[match.group(1).lower()] = match.group(2).strip()
            elif line.strip():
                copy.append(line.strip())
        fields["copy"] = " ".join(copy)
        sections.append(fields)
    return sections


side_headlines = load_sections(SIDE_HEADLINES)

st.set_page_config(
    page_title="The Daily Deep",
    page_icon="🗞️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.html(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=Pirata+One&display=swap');

    :root {
        --ink: #241c15;
        --faded-ink: #665642;
        --red: #741d18;
        --gold: #a98036;
        --paper: #ecdeb8;
        --paper-light: #f5e9c8;
        --rule: #6f5a38;
    }

    .stApp {
        color: var(--ink);
        font-family: "Libre Baskerville", Georgia, serif;
        background-color: var(--paper);
        background-image:
            radial-gradient(circle at 16% 5%, rgba(255,255,255,.38), transparent 28rem),
            radial-gradient(circle at 88% 72%, rgba(98,61,22,.08), transparent 32rem),
            repeating-linear-gradient(91deg, rgba(73,45,17,.018) 0 1px, transparent 1px 8px);
    }
    [data-testid="stHeader"] { background: rgba(236,222,184,.72); }
    .block-container { max-width: 1180px; padding-top: 1.5rem; }
    [data-testid="stImage"] img { display: block; margin: auto; }
    [data-testid="stAppViewContainer"] p,
    [data-testid="stAppViewContainer"] li,
    [data-testid="stAppViewContainer"] label { color: var(--ink); }

    h1, h2, h3 {
        color: var(--red) !important;
        font-family: "Pirata One", Georgia, serif !important;
        letter-spacing: .02em;
    }
    h2 { border-bottom: 2px solid var(--gold); padding-bottom: .18rem; }

    .edition-bar {
        align-items: center;
        border-bottom: 3px double var(--rule);
        border-top: 3px double var(--rule);
        display: grid;
        font-size: .7rem;
        font-weight: 700;
        grid-template-columns: 1fr 1fr 1fr;
        letter-spacing: .1em;
        margin: .35rem 0 1.05rem;
        padding: .42rem 0;
        text-transform: uppercase;
    }
    .edition-bar span:nth-child(2) { text-align: center; }
    .edition-bar span:last-child { text-align: right; }

    .strap {
        color: var(--red);
        font-size: .68rem;
        font-weight: 700;
        letter-spacing: .14em;
        margin-bottom: .25rem;
        text-transform: uppercase;
    }
    .lead-headline {
        border-bottom: 1px solid var(--rule);
        color: #251813;
        font-family: "Pirata One", Georgia, serif;
        font-size: clamp(2.6rem, 6vw, 5.8rem);
        letter-spacing: -.015em;
        line-height: .85;
        margin-bottom: .6rem;
        padding-bottom: .65rem;
        text-align: center;
        text-transform: uppercase;
    }
    .deck {
        font-size: 1.08rem;
        font-style: italic;
        line-height: 1.5;
        margin: 0 auto 1rem;
        max-width: 850px;
        text-align: center;
    }
    .byline {
        color: var(--faded-ink);
        font-size: .7rem;
        font-weight: 700;
        letter-spacing: .1em;
        margin-bottom: .8rem;
        text-align: center;
        text-transform: uppercase;
    }
    .article-copy {
        column-count: 2;
        column-gap: 1.5rem;
        font-size: .86rem;
        line-height: 1.58;
        text-align: justify;
    }
    .article-copy:first-letter {
        color: var(--red);
        float: left;
        font-family: "Pirata One", Georgia, serif;
        font-size: 4.1rem;
        line-height: .72;
        padding: .2rem .35rem 0 0;
    }

    .woodcut {
        background: rgba(250,239,207,.5);
        border: 1px solid var(--rule);
        box-shadow: inset 0 0 26px rgba(80,47,16,.08);
        margin: .7rem 0;
        padding: .8rem;
        text-align: center;
    }
    .woodcut-city { font-size: 4.2rem; letter-spacing: .15rem; line-height: 1.1; }
    .caption { color: var(--faded-ink); font-size: .68rem; font-style: italic; }

    .side-story {
        border-bottom: 1px solid var(--rule);
        margin-bottom: 1rem;
        padding-bottom: .9rem;
    }
    .side-story h3 { font-size: 1.65rem; line-height: 1; margin: .2rem 0 .4rem; }
    .side-story p { font-size: .8rem; line-height: 1.48; margin: 0; }
    .exclusive {
        background: var(--red);
        color: #fff5d8;
        display: inline-block;
        font-size: .62rem;
        font-weight: 700;
        letter-spacing: .14em;
        padding: .2rem .42rem;
        text-transform: uppercase;
        transform: rotate(-1deg);
    }
    .rumor-box {
        background: rgba(219,197,139,.68);
        border: 3px double var(--rule);
        box-shadow: 3px 3px 0 rgba(71,43,17,.15);
        margin-top: 1rem;
        padding: .75rem .9rem;
    }
    .rumor-box h3 { margin: 0 0 .35rem; text-align: center; }
    .rumor-box p { font-size: .76rem; line-height: 1.45; }

    .below-fold {
        border-top: 4px double var(--rule);
        margin-top: 1.25rem;
        padding-top: .75rem;
    }
    .teaser {
        border-right: 1px solid var(--rule);
        min-height: 7rem;
        padding-right: 1rem;
    }
    .teaser h3 { font-size: 1.45rem; line-height: 1.05; margin: .2rem 0; }
    .teaser p { font-size: .76rem; }
    .paper-footer {
        border-top: 1px solid var(--rule);
        color: var(--faded-ink);
        font-size: .65rem;
        letter-spacing: .08em;
        margin-top: 2rem;
        padding: .6rem 0 1rem;
        text-align: center;
        text-transform: uppercase;
    }
    .st-key-lead_article h1 {
        border-bottom: 1px solid var(--rule);
        color: #251813 !important;
        font-size: clamp(2.6rem, 6vw, 5.3rem) !important;
        letter-spacing: -.015em;
        line-height: .88;
        margin-bottom: .45rem;
        padding-bottom: .6rem;
        text-align: center;
        text-transform: uppercase;
    }
    .st-key-lead_article h3 {
        color: var(--ink) !important;
        font-family: "Libre Baskerville", Georgia, serif !important;
        font-size: 1.05rem;
        font-style: italic;
        line-height: 1.45;
        text-align: center;
    }
    .st-key-lead_article h2 { margin-top: 1.4rem; }
    .st-key-lead_article p { font-size: .88rem; line-height: 1.62; }
    .st-key-lead_article blockquote {
        background: rgba(219,197,139,.5);
        border-left: 4px solid var(--red);
        font-style: italic;
        margin: .8rem 0;
        padding: .45rem .8rem;
    }

    @media (max-width: 700px) {
        .edition-bar { grid-template-columns: 1fr; text-align: center; }
        .edition-bar span:last-child { text-align: center; }
        .article-copy { column-count: 1; }
        .teaser { border-right: 0; border-bottom: 1px solid var(--rule); }
    }
    </style>
    """
)

st.image(str(MASTHEAD), width="stretch")
st.html(
    """
    <div class="edition-bar">
      <span>Vol. CXVII · No. 43</span>
      <span>Waterdeep · Thirdday Morning</span>
      <span>One Nib · Free to the Recently Drowned</span>
    </div>
    """
)

main, rail = st.columns([2.15, 1], gap="large")

with main:
    with st.container(key="lead_article"):
        st.markdown(LEAD_STORY.read_text(encoding="utf-8"))

with rail:
    for story in side_headlines:
        label = story.get("label", story.get("section", "City desk"))
        badge = (
            f'<span class="exclusive">{label}</span>'
            if label.lower() == "exclusive"
            else f'<div class="strap">{label}</div>'
        )
        st.html(
            f'<div class="side-story">{badge}<h3>{story["title"]}</h3>'
            f'<p>{story["copy"]}</p>'
            f'<p class="caption">Filed by {story.get("reporter", "The Daily Deep staff")}</p></div>'
        )

    st.html(
        """
        <div class="rumor-box">
          <h3>Quill at the Waterline</h3>
          <p><b>HEARD:</b> Harbor bells sounded through a fog bank that swallowed every other noise.</p>
          <p><b>SEEN:</b> A dry customs clerk stamping papers for a ship not listed in the arrivals book.</p>
          <p><b>DENIED:</b> The tide ledger has always contained an extra eleven minutes after midnight.</p>
          <p class="caption">Collected after midnight by Orrin Quill, Night Correspondent</p>
        </div>
        """
    )

st.html('<div class="below-fold"></div>')
t1, t2, t3 = st.columns(3, gap="large")
with t1:
    st.html('<div class="teaser"><div class="strap">Guildwatch</div><h3>Dockhands Demand Spectral Hazard Pay</h3><p>Guild leaders agree that transparent cargo remains, technically, cargo.</p></div>')
with t2:
    st.html('<div class="teaser"><div class="strap">Dining</div><h3>Green Isles Limes Reach Historic Prices</h3><p>Innkeepers replace garnishes with optimistic descriptions of citrus.</p></div>')
with t3:
    st.html('<div class="teaser" style="border-right:0"><div class="strap">Tomorrow</div><h3>We Spend One Night Aboard the Weeping Gull</h3><p>Our insurance underwriter has requested that we not.</p></div>')

st.html(
    '<div class="paper-footer">The Daily Deep · “All the news that bubbles up” · Offices above Mellin’s Fine Eels, Dock Ward</div>'
)
