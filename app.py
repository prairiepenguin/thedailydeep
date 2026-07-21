from __future__ import annotations

from pathlib import Path

import streamlit as st


ROOT = Path(__file__).resolve().parent
MASTHEAD = ROOT / "assets" / "images" / "daily-deep-masthead.png"
LEAD_STORY = ROOT / "content" / "articles" / "the-meowington-kurfuffle.md"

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
      <span>Vol. CXVII · No. 42</span>
      <span>Waterdeep · Firstday Morning</span>
      <span>One Nib · Two in Dock Ward</span>
    </div>
    """
)

main, rail = st.columns([2.15, 1], gap="large")

with main:
    with st.container(key="lead_article"):
        st.markdown(LEAD_STORY.read_text(encoding="utf-8"))

with rail:
    st.html(
        """
        <div class="side-story">
          <span class="exclusive">Exclusive</span>
          <h3>Masked Lord Spotted Buying Turnips After Midnight</h3>
          <p>Secret civic ritual—or simply a stew? The vendor remembers everything except the face, the voice, and which turnips were purchased.</p>
        </div>
        <div class="side-story">
          <div class="strap">Society scandal</div>
          <h3>Sea Ward Gala Ends in Duel, Engagement</h3>
          <p>The happy couple reportedly exchanged vows immediately after exchanging crossbow bolts.</p>
        </div>
        <div class="side-story">
          <div class="strap">Public warning</div>
          <h3>Is Your Neighbor Three Kobolds in a Cloak?</h3>
          <p>Seven signs the guilds do not want you to notice. Number four may save your pantry.</p>
        </div>
        <div class="rumor-box">
          <h3>Whispers from the Yawning Portal</h3>
          <p><b>HEARD:</b> A noble heir lost the family signet in a game of Three-Dragon Ante.</p>
          <p><b>SEEN:</b> Blue lights beneath the harbor—and merfolk refusing to comment.</p>
          <p><b>DENIED:</b> Durnan absolutely did not punch a ghost. The ghost was unavailable for comment.</p>
        </div>
        """
    )

st.html('<div class="below-fold"></div>')
t1, t2, t3 = st.columns(3, gap="large")
with t1:
    st.html('<div class="teaser"><div class="strap">Guildwatch</div><h3>Bakers Deny Bread-Price Conspiracy</h3><p>“Flour does not grow on trees,” master baker reminds angry crowd.</p></div>')
with t2:
    st.html('<div class="teaser"><div class="strap">Arts & enchantment</div><h3>New Bardic Ballad Ruled a Public Nuisance</h3><p>The chorus remains punishable by a five-shard fine—and is already everywhere.</p></div>')
with t3:
    st.html('<div class="teaser" style="border-right:0"><div class="strap">Tomorrow</div><h3>Ten Cellars That Definitely Aren’t Cult Lairs</h3><p>Our annual property supplement returns, legal review permitting.</p></div>')

st.html(
    '<div class="paper-footer">The Daily Deep · “All the news that bubbles up” · Offices above Mellin’s Fine Eels, Dock Ward</div>'
)
