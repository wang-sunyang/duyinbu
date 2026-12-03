# Licence Scope

This repository uses a **three-layer licence model**. The division follows the
revenue model, not the importance of the code: what ships as a playable build is
treated differently from what is read, and what is read is treated differently
from what is compiled.

## Summary

| Layer | Path | Licence | SPDX |
|---|---|---|---|
| L1 — Narrative and documentation | `docs/**`, and every Markdown file at the repository root (including the notice pages) | CC BY-NC-SA 4.0 | `CC-BY-NC-SA-4.0` |
| L2 — Code | `docs/canon/check_canon.py`, `docs/ops/check_aigc.py`, any `.js` / `.py` / build config committed here, and the `index.html` source inside the release archive | MIT | `MIT` |
| L3 — Release artefacts | The packaged build itself (`duyinbu-<version>.zip`) | All Rights Reserved — no resale, no re-publication | `LicenseRef-Proprietary` |
| — | `LICENSES/**`, `LICENSE` | licence texts, verbatim | — |

`LICENSE` holds the MIT text because that is the licence GitHub must detect for
the code. It grants rights in **code only**. Nothing in it licenses the story.

## The rules behind the split

**0. The licence follows the file, not the path it sits in.**

**1. Executable content follows the code licence, wherever it lives.**
A runnable snippet inside a Markdown file — a shader, a JavaScript block, a config
fragment meant to be executed — is MIT even though the surrounding prose is not.
The file's path decides the prose; the snippet's nature decides the code.

**2. Non-executable content follows the narrative licence, wherever it lives.**
Comments, strings, and text inside `index.html` that constitute story content
(dialogue, item descriptions, chapter titles) remain narrative material under
CC BY-NC-SA 4.0. The executable shell around them is MIT. Where a single file is
genuinely inseparable, the stricter obligation applies to the whole file.

**3. Names are not licensed.**
`渡阴簿`, `Duyinbu`, `Duyinbu · The Ferrying Ledger`, and the series identity are
trademarks of the author and are **not** covered by either licence. Forking and
redistributing the code is permitted; shipping a derivative under these names is
not. Rename your fork.

**4. What is withheld from every layer.**
The trademark, the story, and the packaged build. MIT on the code does not carry
the setting with it: an engine fork that renames itself and writes its own script
is allowed, an engine fork that keeps the twelve houses, the ledger, or the names
is not.

**5. Third-party components are not ours to license.**
See `THIRD_PARTY_NOTICES.md`. Three.js is MIT and remains MIT.

## What this means in practice

**You may**, without asking:
- Read, run, and study everything in this repository
- Fork the code, modify it, publish your modified version under a different name
- Translate the story, redistribute the outlines non-commercially, make fan works
  (CC BY-NC-SA: derivatives stay under the same licence, with attribution)

**You may not**:
- Sell the story, the world, or any derivative of either
- Re-publish a modified build under the original name
- Redistribute the packaged release archive
- Strip the attribution and licence notices

## Commercial use

Commercial licensing of the *content* is available on request — open an issue.
The code needs no permission at all: MIT already grants it.

---
