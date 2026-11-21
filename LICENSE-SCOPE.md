# Licence Scope

This repository is **path-based dual-licensed**. One licence cannot serve both the code and the story, so the split is by path.

## Summary

| Path | Licence | SPDX |
|---|---|---|
| `index.html` inside the release archive (all executable content) | GNU Affero General Public License v3.0 | `AGPL-3.0-only` |
| `README.md`, `README.zh-CN.md` | CC BY-NC-SA 4.0 | `CC-BY-NC-SA-4.0` |
| `LICENSE-SCOPE.md`, `THIRD_PARTY_NOTICES.md` | CC BY-NC-SA 4.0 | `CC-BY-NC-SA-4.0` |
| `docs/**` (outlines, world bible, design notes) | CC BY-NC-SA 4.0 | `CC-BY-NC-SA-4.0` |
| `LICENSES/**` | licence texts, verbatim | — |
| `LICENSE` | AGPL-3.0 text, verbatim | — |

## The rules behind the split

**0. The licence follows the file, not the path it sits in.**
The executable file is distributed through the Releases page rather than committed to the trunk. That changes nothing about the licence: the archive is source as written, unminified, and AGPL-3.0 travels with it. Anyone who obtains the build has the source.

**1. Executable content follows the code licence, wherever it lives.**
If a Markdown or narrative file contains a runnable snippet — a shader, a JavaScript block, a config fragment meant to be executed — that snippet is AGPL-3.0 even though the surrounding prose is not. The file's path decides the prose; the snippet's nature decides the code.

**2. Non-executable content follows the narrative licence, wherever it lives.**
Comments, strings, and text inside `index.html` that constitute story content (dialogue, item descriptions, chapter titles) remain narrative material under CC BY-NC-SA 4.0. The executable shell around them is AGPL-3.0. Where a single file is genuinely inseparable, the stricter obligation applies to the whole file.

**3. Names are not licensed.**
`渡阴簿`, `Duyinbu`, `Duyinbu · The Ferrying Ledger`, and the series identity are trademarks of the author and are **not** covered by either licence. Forking and redistributing the code is permitted; shipping a derivative under these names is not. Rename your fork.

**4. Third-party components are not ours to license.**
See `THIRD_PARTY_NOTICES.md`. Three.js is MIT and remains MIT; our licence does not extend to it.

## What this means in practice

**You may**, without asking:
- Read, run, and study the game
- Fork it, modify it, publish your modified version — provided you offer its source to users who interact with it over a network (AGPL) 
- Translate the game, redistribute the story outline non-commercially, make fan works (CC BY-NC-SA, derivatives stay under the same licence, with attribution)

**You may not**:
- Sell the game, its story, or a derivative of either
- Take the world, characters, or plot and use them in a commercial product of any kind
- Re-publish a modified build under the original name
- Strip the attribution and licence notices

## Commercial use

Commercial licensing is available on request — open an issue. The default answer for a commercial project that respects the setting is a conversation, not a refusal.
