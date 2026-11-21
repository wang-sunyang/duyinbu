---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: c89c46a52b1993ff8b79dee75a9eac4a_91ccbd12e58d11f1bfe1525400dc9a98
    ReservedCode1: SffjlSyb9ZAS20a8yiUA0vYEvg4+7FFTVNxR4EjcN+5m5yl1KNXWsWCKMIAdll1wKYiXRVLZ03kcJVKrjCYkWvrkN8AV99zvNrO3sSoZW2GK/ZuqfX47bt/CiK1dW1hC6fz126hq8G/PZtHHsewPio7J014I2JEu/2/OthpmucbOgLV23VESZ4dfUaA=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: c89c46a52b1993ff8b79dee75a9eac4a_91ccbd12e58d11f1bfe1525400dc9a98
    ReservedCode2: SffjlSyb9ZAS20a8yiUA0vYEvg4+7FFTVNxR4EjcN+5m5yl1KNXWsWCKMIAdll1wKYiXRVLZ03kcJVKrjCYkWvrkN8AV99zvNrO3sSoZW2GK/ZuqfX47bt/CiK1dW1hC6fz126hq8G/PZtHHsewPio7J014I2JEu/2/OthpmucbOgLV23VESZ4dfUaA=
---

# Security Policy

**Duyinbu / The Ferrying Ledger** — a single-file browser game.

Report vulnerabilities to **`nightglean@foxmail.com`**. Do not open a public issue.

---

## Supported versions

This is a solo portfolio project, not a maintained library. Only the following receives fixes:

| Version | Supported |
|---|---|
| `main` (latest commit) | Yes |
| Any tagged release | Only if the tag is the newest |
| Anything older | No — pull latest and retest |

There are no long-term support branches. There is one file and one author.

---

## How to report

Email **`nightglean@foxmail.com`** with the subject prefix `[SECURITY]`.

**Please include:**

- What the issue is, in one paragraph
- Steps to reproduce, or a minimal proof of concept
- Affected browser and version, operating system
- What an attacker gains, concretely — code execution, redirect, data exfiltration, denial of service
- Whether you intend to publish, and on what timeline

**Please do not:**

- Open a public issue
- Post it to social media before contacting me
- Attach a weaponised payload against infrastructure you do not own

Encrypted mail is welcome but not required. If you need a key, ask first and one will be generated.

---

## Response expectations

Be aware of what you are dealing with:

| Stage | Realistic timing |
|---|---|
| Acknowledgement | Within ~14 days |
| Assessment | Within ~30 days |
| Fix | Depends entirely on severity and how much time the author has |

This is an unpaid single-person project. **No bounty, no SLA, no guaranteed fix.** If a report is valid but the fix is expensive, the honest outcome may be a documented limitation rather than a patch. You will be told which.

Credit will be given in the release notes unless you ask otherwise.

---

## In scope

- **Script injection** into the page through any input path (currently none exist, but a future feature could introduce one)
- **Supply-chain compromise** of the CDN-loaded Three.js bundle
- **Malicious pull requests** — obfuscated code, hidden network calls, exfiltration inside a "fix"
- **Denial of service** that crashes the tab or locks the device, through ordinary play
- **Cross-site issues** arising from hosting on GitHub Pages or itch.io
- **Content that leaks spoilers** through a public artefact (see the last section — treated as a real severity here)

## Out of scope

These are design decisions, not defects. Reports about them will be closed.

- **Source code is visible.** Every browser downloads the JavaScript. That is how the web works, and it is stated plainly in `README.md`.
- **Assets can be extracted** from a running page. Procedural textures and synthesised audio exist partly so there is little to extract.
- **Mobile performance on low-end devices.** It runs, sometimes slowly. Compatibility issue, not a vulnerability.
- **Cheating or save manipulation.** There is no save file and no score.
- **The game is frightening.** It is a horror game.

---

## Known limitations, stated honestly

Two real weaknesses exist in the current build. Neither is hidden.

### 1. Three.js is loaded from a CDN without Subresource Integrity

`index.html` loads:

```
https://cdn.jsdelivr.net/npm/three@0.149.0/build/three.min.js
```

If that CDN or that path were compromised, arbitrary code would execute in the player's browser. The fix is a Subresource Integrity hash — a two-line change:

```bash
curl -sL https://cdn.jsdelivr.net/npm/three@0.149.0/build/three.min.js \
  | openssl dgst -sha384 -binary \
  | openssl base64 -A
```

```html
<script src="https://cdn.jsdelivr.net/npm/three@0.149.0/build/three.min.js"
        integrity="sha384-<computed-value>"
        crossorigin="anonymous"></script>
```

**Note:** SRI pins the file to an exact byte sequence. Any CDN-side minification change will break the page. Verify before shipping.

### 2. Inline script weakens Content Security Policy

Because the whole game is inlined into one file, any CSP must permit inline execution. The cheapest useful mitigation, which costs nothing functionally:

```html
<meta http-equiv="Content-Security-Policy"
      content="default-src 'none';
               script-src 'unsafe-inline' https://cdn.jsdelivr.net;
               style-src 'unsafe-inline';
               img-src 'self' data: blob:;
               media-src 'self' blob:;
               connect-src 'self';
               base-uri 'none';
               form-action 'none';
               object-src 'none'">
```

This still blocks `object`/`embed`, form submission, and base-tag hijacking — most of what a static game could be abused for.

A hash-based CSP (`script-src 'sha256-…'`) is stronger but must be recomputed after every edit to the inline block. For a one-person project shipping a single file, that cost is not currently worth paying. That is a trade-off, not an oversight.

---

## If you fork or redeploy this

The weaknesses above travel with the code. If you host a copy, you own them. Minimum hardening:

1. Add the SRI hash to the CDN script tag.
2. Add the CSP meta tag.
3. Serve over HTTPS only.
4. Keep the Three.js version pinned. Do not move to `@latest`.
5. Review dependencies before adding any — better, add none.

---

## Impersonation and piracy

This project is easy to clone. If you find a site selling it, paywalling it, packaging it, or presenting it as someone else's work:

- Check whether it is the authorised distribution first (`github.com/nightglean/duyinbu`). Forks are permitted by licence; **commercial redistribution is not** — see `LICENSE-SCOPE.md` and CC BY-NC-SA 4.0.
- Send the URL to `nightglean@foxmail.com`.
- Do not engage the operator directly.

---

## Spoiler leaks

Not a vulnerability in the technical sense, but the highest-severity damage this project can take. The series is built on a fixed set of reveals that cannot be un-revealed.

Treat these as reportable:

- A public page, wiki entry, review, or video stating the ending or the identity of the vacant hour's family
- An accidentally committed `docs/spoiler/` file or outline fragment
- A pull request carrying narrative content past the public boundary

Report by email, **not** in an issue — an issue describing the leak reproduces the leak. Include the URL and one line saying what was exposed. Do not quote the content itself.

---

*Last updated: 2026-11-21*
*（内容由AI生成，仅供参考）*
