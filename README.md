# Duyinbu · The Ferrying Ledger

**English** | [简体中文](README.zh-CN.md)

> *The ledger that ferries souls across the underworld.*

A Chinese folk-horror game series. One HTML file, zero external assets, opens in a browser and plays.

> **Status and scope.** This repository publishes **source, documentation and offline build artifacts only**. The project has **not** obtained a Chinese game publication licence (版号) and is **not distributed in mainland China** in playable form. No hosted playable build is provided — GitHub Pages is deliberately not enabled. Everything depicted is fiction: the rituals, talismans and incantations in this work are invented for the story, cannot be performed, and should not be imitated.
>
> See [COMPLIANCE.md](COMPLIANCE.md) for the current status and the four outstanding action items, and [ROADMAP.md](ROADMAP.md) for the phase plan.

---

## What this is

A paper-effigy shop sells what the living burn for the dead. Nobody ever asks what the dead want with it.

`Duyinbu` (渡阴簿) is a five-chapter narrative horror series set across the mountain towns of Hunan and Hubei. At its centre is an object: a thread-bound ledger bound in yellow paper, untitled on the cover, written in vertical ink. It does not record the dead. It records **people who are not dead yet** — one name per page, and beneath each name three lines: birthplace, birth hour, and **"what is owed."**

The day a name is struck through, that person dies.

Every chapter gives a complete, rational explanation for what happened. Every chapter also leaves behind one nail that the explanation cannot hold. Five nails, five chapters, one answer — and the answer is still not spoken aloud at the end of chapter five.

This repository is the workshop: the playable demo, the engine notes, and the parts of the world bible that are safe to publish.

---

## Play

**Fastest way** — download `index.html` and double-click it. No build step, no server, no install. It runs offline.

**There is no hosted build.** GitHub Pages is deliberately not enabled and no online playable link is published anywhere. Download the file, run it locally. An itch.io page for overseas distribution will host a **download**, not an in-browser build. See [COMPLIANCE.md](COMPLIANCE.md) for why.

- Single file, ~38 KB, no external asset dependency
- Three.js r149 loaded from CDN (so the very first load needs a network connection)
- Desktop: mouse + keyboard. Mobile: on-screen touch controls

> The demo is playable but the series is unfinished. Expect placeholder audio and rough edges.

---

## Content & safety

Folk horror, played at night, in first person. The start screen repeats this notice before you enter.

| | |
|---|---|
| **Content** | funerals, paper effigies, red weddings, corpses, sudden scares. Suggested **16+** |
| **Light** | short, high-contrast flashes. **Do not play if you have a history of photosensitive epilepsy** |
| **Body** | sudden image and sound stings. Caution if you have a heart or blood-pressure condition, or an anxiety/panic-related condition |
| **Fiction** | every ritual, talisman and incantation here is invented. None of it can be performed. Do not imitate |

No parental guidance label is attached on purpose. This is not a children's product and is not presented as one — the content warning is an age suggestion, not a supervision requirement.

---

## Tech

| Layer | Choice | Why |
|---|---|---|
| Delivery | One `index.html`, inline JS | Anyone can play it in one click; merges deploy in a minute |
| Rendering | Three.js r149 (UMD, CDN) | No bundler, no toolchain, no `node_modules` |
| Textures | Procedural `CanvasTexture` | Zero binary assets, zero load time, zero licensing surface |
| Audio | Web Audio API, fully synthesised | Same reason |
| 3D content | Built in code | The scene is source, not an asset |

The single-file form is a deliberate constraint, not a shortcut. It is the reason this project can be handed to someone as one file. It is *not* a commitment to keep every subsystem in one file forever — a modular `src/` split is on the table once the file exceeds comfortable navigation.

---

## Repository layout

```
.
├── index.html                  # the playable demo — the whole game
├── README.md                   # English (this file)
├── README.zh-CN.md             # 简体中文
├── COMPLIANCE.md               # publication status, red lines, open action items
├── ROADMAP.md                  # phase plan: single track now, dual-track later
├── LICENSE                     # AGPL-3.0 — applies to code
├── LICENSE-SCOPE.md            # which path falls under which licence
├── THIRD_PARTY_NOTICES.md      # third-party components and their terms
└── LICENSES/
    └── CC-BY-NC-SA-4.0.txt     # applies to narrative, docs, world bible
```

---

## Roadmap

### The series

| # | Chapter | Period | Setting | Motif |
|---|---|---|---|---|
| 1 | *The Paper Shop* | 2026 | Zhixi, Wulan County | paper effigies / Ghost Festival / funerals |
| 2 | *Nuo Mask* | Republic era + present | Nuogong Ao | Nuo opera / talismans / mountain spirits |
| 3 | *Water Sleeves* | 1938 + present | Ya Ridge | ghost marriage / red-white collision |
| 4 | *Homecoming* | 1993 + present | Bailuoji | corpse driving / mortuary / mass graves |
| 5 | *The Ancestral Hall* | present + century flashbacks | Chenzhong City | clan law / false god / spirit mediums |

All place names are fictional. Any resemblance to real locations is coincidental.

### Project milestones

- [x] Playable single-file demo
- [x] Five-chapter story outline
- [x] Offline-only delivery — no GitHub Pages, no hosted playable build (by design)
- [ ] itch.io page serving a downloadable build (overseas)
- [ ] Modular source split, keeping the single-file release as a build artifact
- [ ] English localisation of in-game text
- [ ] Chapters 2–5

### Where to find it

| Platform | Role | Status |
|---|---|---|
| **GitHub** | Source, world bible, devlog | live |
| **itch.io** | Playable pages, overseas payments | planned |
| **Patreon** | Recurring support (international) | planned |
| **爱发电 (Afdian)** | Recurring support (mainland China) | planned |
| **WeChat Tip Code** | One-off tipping (mainland China) | planned |

Links will be filled in here as each page goes live. No page is being promoted before it exists.

---

## Publication status

**One track, for now.** The series is developed and distributed as one work. Nothing in its core is adjusted for approval, and there is no alternative edition in progress.

| | |
|---|---|
| Mainland China | Documentation, art, research notes and support pages only — **no playable form** |
| Overseas | Downloadable builds on Steam / itch.io |
| Publication licence (版号) | Not obtained; not being applied for |
| Hosted playable build | Not provided, by design |

If overseas distribution works out, a mainland-facing edition may be considered as a separate, later track. It would reuse nothing from the main line except the name. The reasoning is in [ROADMAP.md](ROADMAP.md); the four zero-cost action items currently open are in [COMPLIANCE.md](COMPLIANCE.md).

---

## Licensing

This project is **path-based dual-licensed**, because code and story have opposite needs: code wants to travel, narrative wants to stay yours.

- **Code** — `index.html` and everything executable in it: **AGPL-3.0**. If you modify it and let people interact with it over a network, you must offer those users the source.
- **Narrative and docs** — story outlines, world bible, design notes: **CC BY-NC-SA 4.0**. Share and adapt freely, no commercial use, derivatives under the same licence.
- **Name and series marks** — `渡阴簿` / `Duyinbu` and the series identity remain all rights reserved. Fork the code, don't ship it under this name.

See [LICENSE-SCOPE.md](LICENSE-SCOPE.md) for the exact path-by-path split.

Commercial licensing enquiries: open an issue.

---

## Contributing

This is a one-person project with an open door. Bug reports, typo fixes, rendering oddities on your device, and translation corrections are all welcome.

Before a large pull request, open an issue first — the series is tightly plotted and some changes will conflict with later chapters. I would rather say no early than unwind it later.

---

## A note on the source

This repository accepts contributions under the licences above. By opening a pull request you agree your contribution may be distributed under them.
