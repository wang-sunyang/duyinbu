---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: c89c46a52b1993ff8b79dee75a9eac4a_1a2154aae58d11f1bfe1525400dc9a98
    ReservedCode1: sYOTxLsl65rwj73Pjf8dyCMeDi7V8FcN2mL6DEX5lSdUdK6Cz14gLqpZFmsSMwcnyfHFVWFJ5+CkWYqqj7BDJxIq7N/5RfxgRvTbkmCj4MYmDF+wrncMwK9Ib6D/Dv/cGX1X3oSfQocXGdeF3KVyBEtx8kNJAzS9WbzUzHqRYofblYSV/A0fFsRqbzk=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: c89c46a52b1993ff8b79dee75a9eac4a_1a2154aae58d11f1bfe1525400dc9a98
    ReservedCode2: sYOTxLsl65rwj73Pjf8dyCMeDi7V8FcN2mL6DEX5lSdUdK6Cz14gLqpZFmsSMwcnyfHFVWFJ5+CkWYqqj7BDJxIq7N/5RfxgRvTbkmCj4MYmDF+wrncMwK9Ib6D/Dv/cGX1X3oSfQocXGdeF3KVyBEtx8kNJAzS9WbzUzHqRYofblYSV/A0fFsRqbzk=
---

# Contributing to Duyinbu

**Read this first. Three rules, in order of importance.**

1. **No spoilers. Ever.** Not in issues, not in PRs, not in commit messages, not in branch names.
2. **No new dependencies.** This project ships as one HTML file with zero external assets. That is a feature, not an accident.
3. **No story rewrites.** The narrative is a single authored work. Suggestions about *craft* are welcome; suggestions about *plot* are not.

If those three are fine with you, everything below is details.

---

## What this repository is

`duyinbu` is a **portfolio-first** project: a playable single-file demo and a bounded slice of the public world-building for *Duyinbu: The Ferrying Ledger*, a Chinese folk-horror series in development by one person.

It is:

- a playable demo you can open and finish in one sitting;
- a public narrative layer (sanitised world-building, aesthetics, regional research);
- a place to report bugs and portability problems.

It is **not**:

- a roadmap-driven open-source product;
- a crowd-sourced writing project;
- a place to request features on a schedule.

Responses may take weeks. This is a solo project, and the author's first obligation is to the work itself.

---

## What we genuinely want

These are all low-risk, high-value, and will be merged quickly.

| Contribution | What to include |
|---|---|
| **Bug reports** | Browser + version + OS, exact steps, expected vs actual, console output if any |
| **Mobile / WebGL compatibility** | Device model, OS version, whether touch controls and audio both work |
| **Performance issues** | Frame rate, where it drops, device spec |
| **Accessibility** | Keyboard-only play, colour contrast, motion sensitivity |
| **Translations** | New locale files for README and UI strings; keep terminology consistent with `README.md` |
| **Documentation typos** | Direct PR, no issue needed |

---

## What we will not merge

This list is not negotiable, and PRs in these categories are closed without extended discussion.

- **Any narrative content that reveals or alters the plot.** Including: endings, twists, the identity of the missing twelfth family, chapter summaries beyond what is already public, character fates.
- **Story suggestions.** "What if the protagonist…" belongs in your own project. This one has an outline already finished.
- **New dependencies, bundlers, frameworks, or a build step.** No npm, no webpack, no Vite, no React. The shipping artefact must remain a single file that runs on double-click.
- **External asset files.** Textures must stay procedural (`CanvasTexture`); audio must stay synthesised (Web Audio API). Do not add `.png`, `.mp3`, `.glb`, fonts, or sprite sheets.
- **Reskins, forks-for-redistribution, or "remastered" versions.** Forking for personal learning is fine. Publishing a derivative game is not.
- **AI-generated art, audio, or text.** Provenance cannot be verified, and this project's value rests on authored material.
- **Real place names or real people.** All toponyms in this series are invented. Do not "correct" them to real locations.

---

## Licensing, and what your contribution becomes

This repository uses **path-based dual licensing**. See `LICENSE-SCOPE.md` for the authoritative mapping.

| Path | Licence |
|---|---|
| Code (`*.html`, `*.js`, `src/`) | **AGPL-3.0** |
| Narrative, documentation, world-building (`docs/`, `*.md` prose) | **CC BY-NC-SA 4.0** |
| Third-party components | See `THIRD_PARTY_NOTICES.md` |

**By opening a pull request you agree that your contribution is licensed under the licence already covering that path.** Inbound equals outbound. No CLA is required and none will be sent.

If you cannot agree to that, please open an issue describing the change instead of submitting code.

### A note on AGPL and the web

This is a browser game, so players receive a full copy of the JavaScript. AGPL-3.0 protects the *code*; CC BY-NC-SA 4.0 protects the *work*. Neither prevents viewing source, and neither is meant to. If you are looking for obfuscation, this is not that project.

---

## Spoiler policy

This is the section that matters most. The series is built on a fixed ending and a fixed set of reveals. A single leaked sentence can destroy a reader's first experience, and there is no way to un-leak it.

### Directory separation

```
docs/bible/     → public. Safe to read, safe to quote, safe to discuss.
docs/spoiler/   → not in this repository. Never propose adding it.
```

If you believe something belongs in `docs/bible/`, ask in an issue first, describing the *type* of information without stating the content.

### In issues and PRs

- Describe mechanics, not mysteries. "The inventory check fails on the third item" is fine. "The third item is the one that opens the door because…" is not.
- Do not name the empty hour's family, describe their trade, or speculate about why the seat is vacant.
- If a bug report requires revealing a plot point, **stop and email `nightglean@foxmail.com` instead**. Describe the symptom; the maintainer can reproduce the rest.

### In commits

Commit messages are public and permanent. Keep them mechanical:

```
fix: correct altar collision box
docs: clarify licence scope table
perf: reduce texture generation calls
```

Branch names too: `fix/altar-collision`, never `feature/the-missing-family`.

---

## Code rules

The demo is a single HTML file, currently ~38 KB, with Three.js r149 loaded as a UMD global from CDN.

**Must hold:**

- One file. Inline `<style>` and `<script>`.
- No build step, no transpilation, no module bundler.
- Three.js pinned to **r149 UMD** (`three.min.js`), not ESM, not a newer major.
- All textures generated at runtime via `CanvasTexture`. No image files.
- All audio synthesised via Web Audio API. No audio files.
- Desktop: WASD + mouse + pointer lock. Mobile: left virtual stick, right-half drag for look, on-screen buttons.
- Must degrade gracefully if the CDN is unreachable (a readable message, not a black screen).

**Before submitting:**

```bash
node --check dist/index.html   # or extract the script block first
```

There is no automated test suite and no headless browser in the author's environment, so **state explicitly in your PR how you verified the change** — which browser, which device, what you did, what you saw.

**Style:**

- Match the surrounding code. It is plain ES, no classes-based architecture, no TypeScript.
- Comment in English or Chinese; be brief.
- Do not reformat files you are not otherwise changing. Large whitespace diffs will be rejected.

---

## Pull request checklist

Copy this into your PR description:

```
## What changed

## Why

## How I verified it
- Browser / version:
- Device / OS:
- Steps performed:
- Result observed:

## Does this touch narrative text? (yes / no)
## Does this add a file or dependency? (yes / no — if yes, explain why it is unavoidable)
## I agree my contribution is licensed under the licence covering this path. (yes)
```

A PR that skips the verification section will be asked to add it before review.

For anything larger than a typo or a one-line bug fix, **open an issue first**. It saves both of us a rewrite.

---

## Conduct

This project draws on real folk practice — funerary rites, household religion, regional ritual, and the grief that surrounds them. Handle that material as what it is: someone's actual tradition, not scenery.

- No disparagement of real regions, ethnic groups, or religious practice.
- No "creepy exotic" framing of living customs. If a practice is described, describe it accurately.
- No content that depicts real named persons, real institutions, or real tragedies.
- Disagreement about craft is welcome and should stay about the work.

Maintainers may close threads that cross these lines, without debate.

---

## Contact

**Maintainer: `nightglean@foxmail.com`**

- Bugs, portability, documentation: open an issue.
- **Anything that involves plot, or that cannot be said in public: email `nightglean@foxmail.com`.** Do not open a public issue to work around the spoiler policy.
- Security issues: read `SECURITY.md` first. Email, never a public issue.

---

*This document is deliberately short. Anything not covered here is probably not wanted — ask first, and the answer will usually be "yes, but smaller."*
*（内容由AI生成，仅供参考）*
