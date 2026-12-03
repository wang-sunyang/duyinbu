# Duyinbu · The Ferrying Ledger

**English** | [简体中文](README.zh-CN.md) | [Documentation index](docs/README.md)

> *The ledger that ferries souls across the underworld.*

A Chinese folk-horror game of five chapters. One HTML file, zero external assets, opens in a browser and plays. **The game ends; the ledger does not.**

> **Status and scope.** This repository publishes **source, documentation and offline build artifacts only**. The project has **not** obtained a Chinese game publication licence (版号) and is **not distributed in mainland China** in playable form. No hosted playable build is provided — GitHub Pages is deliberately not enabled. Everything depicted is fiction: the rituals, talismans and incantations in this work are invented for the story, cannot be performed, and should not be imitated.
>
> See [COMPLIANCE.md](COMPLIANCE.md) for the current status and the four outstanding action items, [ROADMAP.md](ROADMAP.md) for the phase plan, and [docs/README.md](docs/README.md) for the full document set.

---

## What this is

A paper-effigy shop sells what the living burn for the dead. Nobody ever asks what the dead want with it.

`Duyinbu` (渡阴簿) is a five-chapter narrative horror game set across the mountain towns of Hunan and Hubei. At its centre is an object: a thread-bound ledger bound in yellow paper, untitled on the cover, written in vertical ink. It does not record the dead. It records **people who are not dead yet** — one name per page, and beneath each name three lines: birthplace, birth hour, and **"what is owed."**

The day a name is struck through, that person dies.

Every chapter gives a complete, rational explanation for what happened. Every chapter also leaves behind one nail that the explanation cannot hold. Five nails, five chapters, one answer — and the answer is still not spoken aloud at the end of chapter five.

This repository is the workshop: the playable demo, the engine notes, and the parts of the world bible that are safe to publish.

---

## What it is about

The work states its position plainly: **what it criticises is the marriage system under patriarchy.** Not the women that system consumed, and not any one person or generation that carried it out.

Ghost marriage, the clan rule that keeps daughters out of the genealogy, a daughter's life and death folded into a single entry in the accounts — in this work none of these are decorative folklore. They are the mechanism. Each chapter asks the same question in a different costume: **why is it always the daughter?** The answer is not a ghost. The answer is a rule that was written down, copied out, audited year after year, and never once questioned.

Two things this work does not do. **It does not turn women into symbols of suffering** — every woman in the ledger had a will of her own, and the story states what she wanted before it states what was done to her. **It does not offer moral consolation** — the ending does not punish the guilty or reward the good; it leaves behind only "one more person short."

The target is the rulebook. Rules are written by people, which means people can take them apart.

---

## Play

**Fastest way** — download `index.html` from Releases and double-click it. No build step, no server, no install. It runs offline.

**There is no hosted build.** No in-browser playable build is published anywhere, and GitHub Pages is not enabled — playable files are distributed only as Release downloads, run locally. An itch.io page for overseas distribution will host a **download**, not an in-browser build. See [COMPLIANCE.md](COMPLIANCE.md) for the distribution scope and open items.

- Single file, ~38 KB, no external asset dependency
- Three.js r149 loaded from CDN (so the very first load needs a network connection)
- Desktop: mouse + keyboard. Mobile: on-screen touch controls

> The demo is playable; the remaining chapters are still in script. Expect placeholder audio and rough edges.

---

## Content & safety

Folk horror, played at night, in first person. The start screen repeats this notice before you enter.

| | |
|---|---|
| **Content** | funerals, paper effigies, red weddings, corpses, sudden scares. Suggested **16+** |
| **Light** | short, high-contrast flashes. **Do not play if you have a history of photosensitive epilepsy**. A *reduce flicker* switch on the start screen (also `R` in-game, or the on-screen 闪 button) suppresses screen flashes and high-frequency light pulsing; it defaults on when the system requests reduced motion |
| **Body** | sudden image and sound stings. Caution if you have a heart or blood-pressure condition, or an anxiety/panic-related condition |
| **Fiction** | every ritual, talisman and incantation here is invented. None of it can be performed. Do not imitate |

No parental guidance label is attached on purpose. This is not a children's product and is not presented as one — the content warning is an age suggestion, not a supervision requirement.

---

## Tech

| Layer | Choice | Why |
|---|---|---|
| Delivery | One `index.html`, inline JS, shipped as a release archive | Unzip, double-click, play — no install, no server, no network |
| Rendering | Three.js r149 (UMD, CDN) | No bundler, no toolchain, no `node_modules` |
| Textures | Procedural `CanvasTexture` | Zero binary assets, zero load time, zero licensing surface |
| Audio | Web Audio API, fully synthesised | Same reason |
| 3D content | Built in code | The scene is source, not an asset |

The single-file form is a deliberate constraint, not a shortcut. It is the reason this project can be handed to someone as one file. It is *not* a commitment to keep every subsystem in one file forever — a modular `src/` split is on the table once the file exceeds comfortable navigation.

---

## Documentation

Everything written down lives in [`docs/`](docs/README.md) — one index, six folders.

| Folder | Contents |
|---|---|
| [`docs/canon/`](docs/canon/README.md) | **The canon.** Four layers, version **v3.2**: iron laws, the number registry, the ruling log, the world bible, three fascicles — plus the script that checks them |
| [`docs/story/`](docs/story/) | The five-chapter outline, the thousand-year cut with full character files, one standalone five-scene unit |
| [`docs/design/`](docs/design/) | The twelve-house matrix, the twelve-hour duty rota, the walking-men branch, the house that stays empty, the art spec, and the cross-media horror design reference |
| [`docs/research/`](docs/research/) | Folklore sourcing, genre positioning, regional expansion, compliance, repository strategy, one browser benchmark |
| [`docs/ops/`](docs/ops/) | How the canon was stabilised, the universe conversion, the expansion formula, the four-week acceptance run |
| [`docs/legacy/`](docs/legacy/) | Superseded drafts. Read-only, kept on purpose |

Two rules, and they carry the weight:

- **Numbers live in [`docs/canon/NUMBERS.md`](docs/canon/NUMBERS.md) and nowhere else.** No second copy, in any file, anywhere.
- **Numbers change in one order**: add a ruling to `RULINGS.md` → change `NUMBERS.md` → then fix whatever quotes it.

The canon is checkable, not just readable:

```bash
cd docs/canon
python3 check_canon.py                             # read-only
python3 check_canon.py --write                     # rewrite the contradiction report
python3 check_canon.py --code /path/to/index.html  # include rota-versus-code
```

The trunk carries no game source — the playable file exists only inside release archives — so the rota-versus-code check is skipped and reported as a single MINOR:

| Run | Result |
|---|---|
| Trunk as-is | `BLOCKER 0 ｜ MAJOR 0 ｜ MINOR 1 ｜ PASS 44` |
| Pointed at the game source | `BLOCKER 0 ｜ MAJOR 0 ｜ MINOR 0 ｜ PASS 48` |

The docs are written in Chinese; these two READMEs are the English-facing surface. No English translation of the canon is planned — it is a working document, not a manuscript.

---

## Repository layout

```
.
├── README.md                   # English (this file)
├── README.zh-CN.md             # 简体中文
├── COMPLIANCE.md               # publication status, red lines, open action items
├── ROADMAP.md                  # phase plan: single track now, dual-track later
├── CONTRIBUTING.md             # how to send a patch
├── CONTRIBUTING.zh-CN.md
├── SECURITY.md                 # how to report a vulnerability
├── SECURITY.zh-CN.md
├── LICENSE                     # MIT — applies to code only
├── LICENSE-SCOPE.md            # which path falls under which licence
├── THIRD_PARTY_NOTICES.md      # third-party components and their terms
├── LICENSES/
│   ├── MIT.txt                 # applies to code
│   └── CC-BY-NC-SA-4.0.txt     # applies to narrative, docs, world bible
└── docs/
    ├── README.md               # index — read this one first
    ├── canon/                  # single source of truth (v3.2) + check_canon.py
    ├── story/                  # outlines and scripts
    ├── design/                 # houses, rota, walking-men, art spec
    ├── research/               # folklore, positioning, compliance
    ├── ops/                    # production and engineering records
    └── legacy/                 # superseded drafts
```

No `index.html` here. The playable thing comes from Releases only — an HTML file sitting in a trunk can be rendered into a playable page by any third-party preview service from a single raw URL, and that cannot be blocked by a notice. So it gets no position to be rendered from. Licences and asset notes travel inside the archive.

The docs are the opposite case and are published in the trunk on purpose: a document that cannot be read without downloading an archive is a document nobody reads.

---

## Roadmap

### Chapters

| # | Chapter | Period | Setting | Motif |
|---|---|---|---|---|
| 1 | *The Paper Shop* | 2026 | Zhixi, Wulan County | paper effigies / Ghost Festival / funerals |
| 2 | *Nuo Mask* | Republic era + present | Nuogong Ao | Nuo opera / talismans / mountain spirits |
| 3 | *Water Sleeves* | 1938 + present | Ya Ridge | ghost marriage / red-white collision |
| 4 | *Homecoming* | 1993 + present | Bailuoji | corpse driving / mortuary / mass graves |
| 5 | *The Ancestral Hall* | present + century flashbacks | Chenzhong City | clan law / false god / spirit mediums |

All place names are fictional. Any resemblance to real locations is coincidental. **The column lists motifs, not selling points: all five chapters point at the same ledger.**

### Project milestones

- [x] Playable single-file demo
- [x] Five-chapter story outline
- [x] Canon stabilised — four layers, 20 iron laws, 29 rulings, script-checked
- [x] Offline-only delivery — no GitHub Pages, no hosted playable build (by design)
- [x] Documentation consolidated under `docs/`
- [ ] itch.io page serving a downloadable build (overseas)
- [ ] Modular source split, keeping the single-file release as a build artifact
- [ ] English localisation of in-game text
- [ ] Chapters 2–5

### Where to find it

| Platform | Role | Status |
|---|---|---|
| **GitHub** | Source, canon, devlog | live |
| **itch.io** | Playable pages, overseas payments | planned |
| **Patreon** | Recurring support (international) | planned |
| **爱发电 (Afdian)** | Recurring support (mainland China) | planned |
| **WeChat Tip Code** | One-off tipping (mainland China) | planned |

Links will be filled in here as each page goes live. No page is being promoted before it exists.

---

## Publication status

**One track, for now.** One work, five chapters, developed and distributed as a single release. Nothing in its core is adjusted for approval, and there is no alternative edition in progress. **The book closes; the ledger page does not.**

| | |
|---|---|
| Mainland China | Documentation, art, research notes and support pages only — **no playable form** |
| Overseas | Downloadable builds on Steam / itch.io |
| Publication licence (版号) | Not obtained; not being applied for |
| Hosted playable build | Not provided, by design |

If overseas distribution works out, a mainland-facing edition may be considered as a separate, later track. It would reuse nothing from the main line except the name. The reasoning is in [ROADMAP.md](ROADMAP.md); the four zero-cost action items currently open are in [COMPLIANCE.md](COMPLIANCE.md).

---

## Delivery

There is exactly one form of the playable thing: **an offline archive**.

| | |
|---|---|
| **Sole entry point** | `duyinbu-<version>.zip` on the Releases page. Unzip, double-click `index.html`, open it in a local browser |
| **Repository contents** | Docs and licences only; no HTML in the trunk. The playable file exists only inside the release archive |
| **Not done** | No GitHub Pages; no hosted playable URL; no "click and play" build hosted on any platform |

The first release archive ships with the phase-one demo. Until then there is no playable form in this repository: no "take a quick look" link is parked here in advance.
| **Mainland China** | No playable form (see above) |

Offline delivery is not a gesture, it is isolation. A page that a URL can open turns a source repository into an online publication — and when the form changes, so does every rule that applies to it.

The archive holds **source as written** — not minified, not obfuscated, no build step. Getting the zip means getting the source, which is the whole of the offer; a second copy in the trunk is not required.

---

## Third-party preview and playability

**The `index.html` in this repository is not authorised, and is not permitted, to be rendered into a playable view and offered to the public by any third-party service.**

The prohibition covers, without being limited to: htmlpreview and its mirrors, statically.io, the HTML-rendering endpoints of jsDelivr / raw.githack / rawgit-class CDNs, "GitHub repository online preview" sites, embedded preview panes in IDEs and editors, and any mirror, proxy, aggregator or fork site that repackages this source as a "web version / H5 version / online demo / play without installing".

What this does, and what it does not do:

- **It is not a licence term.** It does not narrow [LICENSE](LICENSE) or [LICENSE-SCOPE.md](LICENSE-SCOPE.md), and it imposes no technical restriction — other people's servers are not mine to control.
- **It fixes where responsibility sits.** It pins the act of offering playable content to whoever actually hosts it. This project has never provided, linked to, or recommended a hosted playable form.
- **It does not absolve me.** A notice cannot stop a renderer. It lets good-faith third parties steer clear early, and it adds one point of argument if a dispute ever arrives. What actually works is the section above: never publishing an address that plays.
- **Reports are handled.** Uses of the above will be listed here and rights reserved; no third-party hosted build will receive support, fixes or updates from this project.

---

## Asset provenance

| Category | Origin | Marking |
|---|---|---|
| Textures, materials, scene | Generated procedurally in code (`CanvasTexture`) — **not** model output | — |
| Sound and ambience | Synthesised at runtime with the Web Audio API, no samples | — |
| Key art, posters, promo images (published outside this repo) | Generative model output, hand-retouched | Visible in-image label; tool-written metadata retained, not stripped, not erased by re-compression |
| Written documents in `docs/` | Drafted with AI assistance, then reviewed, corrected and ruled on by hand | Visible label in plain text at the end of each file — not an HTML comment; no fabricated content-producer codes |
| Typefaces | System fonts, not redistributed | See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) |

Under the Measures for Labeling AI-Generated Synthetic Content (in force 2025-09-01), AI-made art ships with a visible label and unwashed metadata. The demo's visuals and audio are generated live by code, so they are not AIGC and there is no metadata to wash. The written documents are a different case and are labelled as such: machine-drafted, human-ruled, each carrying one visible mark at the end of the file. No service-provider identifier code is invented for them — this is personal creative work, not a service offering. Unlicensed assets do not enter this repository; anything of doubtful origin is removed and replaced.

---

## Licensing

This project is **licensed in three layers**, because code, story and build have three different needs: code wants to travel, narrative wants to stay yours, and the build is the thing that is actually sold.

- **Code** — `index.html` and everything executable in it: **MIT**. Take it, fork it, ship it, rename it.
- **Narrative and docs** — story outlines, world bible, design notes, everything under `docs/`: **CC BY-NC-SA 4.0**. Share and adapt freely, no commercial use, derivatives under the same licence.
- **Release archive** — the playable build itself: **All Rights Reserved**. No resale, no re-publication.
- **Name and world marks** — `渡阴簿` / `Duyinbu` and the Duyinbu world remain all rights reserved. Fork the code, don't ship it under this name.

See [LICENSE-SCOPE.md](LICENSE-SCOPE.md) for the exact path-by-path split.

### Beyond the licence: territory and use

Licensing and distribution are different questions. A licence says what you may do with the work; the table below says where I publish it. It is a statement of fact, not an added condition.

| | Permitted |
|---|---|
| **Mainland China** | Personal local play, offline copying, reading and non-commercial fan work. **No hosted playable form is provided or permitted** |
| **Overseas** | Downloadable builds via itch.io / Steam |
| **Forking and reposting** | Allowed, but not as a publicly hosted playable version, and not under this name |

The code is deliberately loose — MIT asks for nothing but the notice. The narrative is deliberately tight — non-commercial, share-alike. The tension is the point: anyone may take the engine and build their own thing with it, and no one may take this world and sell it. MIT does not carry the setting with it; a fork that keeps the twelve houses, the ledger, or the names is not a code fork, it is a derivative of the story.

Commercial licensing enquiries: open an issue.

---

## Contributing

This is a one-person project with an open door. Bug reports, typo fixes, rendering oddities on your device, and translation corrections are all welcome.

Before a large pull request, open an issue first — the work is tightly plotted and some changes will conflict with later chapters. I would rather say no early than unwind it later.

If you want to change something in `docs/canon/`, read [`docs/canon/README.md`](docs/canon/README.md) first. The canon has an order of operations, and a patch that skips it will be sent back.

---

## A note on the source

This repository accepts contributions under the licences above. By opening a pull request you agree your contribution may be distributed under them.

---

> Drafted with AI assistance, reviewed and ruled on by hand. 2026-11-22
