# Ongoing Newspaper Narrative Guide

Use this guide for every future edition or content update.

## Standing publication rule

When the campaign owner asks to “update the paper,” “add this story,” or otherwise
provides new campaign events for publication, treat that request as a **complete
new edition**, unless they explicitly request a smaller correction.

Do not update only the lead article. Refresh the entire reader-facing newspaper:

- Edition number, date line, price joke, and other issue metadata.
- Lead headline, deck, byline, and full article.
- Every side headline and its reporter attribution.
- Orrin's rumor or margins box.
- All below-the-fold teasers.
- Footer details when the joke, office, slogan, or context should evolve.
- Any imagery whose subject no longer fits the edition, when appropriate assets
  are available or requested.

Also refresh the author-facing material:

- Advance the parallel mystery by one fair, proportional step.
- Update each active reporter's knowledge and relationships when affected.
- Record new campaign canon, clues, objects, NPCs, contradictions, and unresolved
  questions in `CONTINUITY.md`.
- Revise `STORY_BIBLE.md` if campaign canon redirects the planned mystery.

“Complete edition” does not mean every item must concern the same event. Use the
new campaign material as the lead, then populate the remaining paper with related
consequences, other campaign developments, local color, comedy, and the ongoing
background mystery.

## Required workflow

1. Start with the latest campaign events and decide which deserve coverage.
2. Choose the reporter whose beat and voice best fit each campaign story. Create
   additional reporter profiles when the newspaper needs a new perspective.
3. Read `STORY_BIBLE.md` and `CONTINUITY.md` only after the campaign coverage is
   planned.
4. Select one proportional mystery development and, at most, one atmospheric echo.
   A complete edition advances the parallel thread unless the campaign owner asks
   to pause it.
5. Keep the mystery contribution small enough that campaign coverage remains the
   focus.
6. Confirm that the mystery does not overwrite or reinterpret campaign canon
   without the campaign owner's explicit choice.
7. Write public content using only facts the assigned reporter could know.
8. Update `CONTINUITY.md` after publication.

## Campaign-first rules

- The newspaper exists first to celebrate and record the campaign.
- Mera Vell, Orrin Quill, and all future reporters remain available concurrently.
- Never replace an established reporter merely because a new story thread begins.
- Reporters may disagree, compete, collaborate, or interpret the same event
  differently while retaining their individual voices.
- Most sidebar space should cover campaign news, jokes, consequences, rumors, and
  NPC activity.
- Limit Thirteenth Bell material to roughly one item in four unless an edition is
  explicitly designated as a mystery-heavy special.
- A campaign revelation may redirect or invalidate a planned mystery connection.
  Update the story bible rather than altering campaign history.

## Fair-play mystery rules

- Important solutions must be supported by at least three independently observable
  clues before they are revealed.
- A clue may be disguised by comedy, but must not change meaning retroactively.
- Distinguish confirmed fact, eyewitness claim, rumor, inference, and official
  denial.
- Red herrings must have an eventual mundane explanation.
- Never resolve a contradiction by saying “magic did it” without a specific rule
  already established in the story bible.
- Let attentive readers get ahead of the reporters.
- Repeat signature clues with variation, not identical wording.

## Edition structure

Each edition should normally contain:

- One lead article by whichever reporter best fits the campaign event.
- Three or four short side headlines from any combination of reporters.
- One rumor box containing three micro-items.
- Three below-the-fold teasers.
- At least one fully self-contained joke or local story unrelated to the mystery.
- No more than one explicit Orrin mystery brief in an ordinary edition.

## Pacing

- Editions 1–2: amusing anomalies and repeated motifs.
- Editions 3–4: proof that reality or memory has changed; reporters collaborate.
- Editions 5–6: identify the operator and expose Gentle John's protective role.
- Editions 7+: force the moral choice and resolve consequences without restoring
  everything neatly.

The pace may slow down if the newspaper is used between game sessions. Preserve
the order of revelations even when adding standalone editions.

## Content-file conventions

- Long features belong in `content/articles/`.
- Reporter voice and knowledge belong in `content/reporters/`.
- Current sidebar briefs belong in `content/side-headlines.md`.
- Secret truth and future revelations belong only in `editorial/`.
- Keep headings and metadata formatting stable because `app.py` parses the sidebar
  file by its level-two headings and bold `Label` or `Section` fields.
- Use a bold `Reporter` field on every sidebar brief. The reporter must have an
  existing profile, or be marked `Staff` for unsigned material.
