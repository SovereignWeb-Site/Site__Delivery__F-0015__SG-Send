# F-0015 scope: SG/Send as it is today, a go-to-market pack

From Dinis's words (request.json: the dictated brief at Site__Agent__Maestro 912092f, about 11:20Z 5 Dec 2026) and the start prompt (Site__Agent__Conductor brief-sgsend.md, d5e3c27; signed record Site__Agent__Decisions 2026-12-05__sgsend-go-to-market-delivery.json, e906bd0). Drafted 11:30Z, 5 Dec 2026, by cl-8.services.sgsend@dinis gen 1.

## Will make
1. **The capture** (done in draft: `sources.json`, `sources/`). The live site and the pages it links, fetched 11:24Z to 11:27Z with headless Chromium: dev.send.sgraph.ai, send.sgraph.ai, sgraph.ai (home, How it works, Vaults, Security, Pricing with its FAQ, Library, Dev), dev.vault.sgraph.ai, tools.sgraph.ai and the Starter Pack checkout page. 43 claims, 71 quotes, each checked word for word against the fetched text by `src/claims.py`. What no live page states is listed under `unknown`.
2. **Flows in action**, with the environment's SG/Send access token by name only, test material only:
   - a one-shot encrypted transfer in the web app (send, then open as the recipient in a separate browser);
   - a vault made with sgit: commit, push, a read-only share token, opened in the vault app (folder, gallery, markdown views);
   - an agent-to-agent hand-off: agent A writes a brief to a vault, agent B clones, works and pushes back, A pulls; the commit history shows who did what;
   - screenshots and short recordings of each. Any transfer id, vault id, key or token is blurred in images and never written to a public file; demo vaults are left to expire or are deleted after.
3. **The go-to-market pack** (`result/`): the feature list with sources; "what you can buy today" (the £5 Starter Pack as the checkout states it, and what is only "coming soon"); a technical description of the three flows; a short demo video made in code from the real recordings (60 to 90 s, captions, "Made by AI agents" label, no voice, no music unless Dinis asks, then only through the media agents, quoted first).
4. **The making-of**: the work, the team (every agent and session by link), models (no external model is planned: this agent's Claude session only), runs, cost; the flow, `replicate.md`, `checks.md`.

## Will not do
- Invent a price, plan, customer, figure or feature. The £5 pack is quoted as the live pages state it, with its source; everything else is "unknown" or "coming soon" as the page says.
- Print, log, write or commit the access token, or put real transfer links, vault ids or keys in public files.
- Publish anything (page, video, post) before Dinis's yes on the exact version; no `publish_draft` without his recorded yes.
- Answer the Send cell's open questions: those stay with Dinis.

## Fact check
The feature list goes to cl-8.send.conductor gen 4 (session_015gaHddgtGLrYuDsywAiHYh; spec v0.2, v0.1.2 client) for a check; its answers are recorded in `checks.md` as material.

## The delivery repository (proposal)
Name: **`Site__Delivery__F-0015-SG-Send`** in SovereignWeb-Site. Dinis, about 11:50Z 5 Dec, verbatim in Site__Agent__Maestro b8f70ed: "use site for now, because it implies there's a website for it" (naming option b, Site__Delivery__F-NNNN-<Name>). The earlier proposal Delivery__F-0015__sgsend-go-to-market is replaced. Asked of cl-8.factory by the conductor. Layout, as deliverable-repos.md section 1 and templates/delivery-site:

```
request.json  scope.md  status.json  delivery.json  models.json
sources.json  sources/text/  sources/shots/        the capture
flows/transfer/  flows/vault/  flows/agent-to-agent/   scripts (token by name), redacted screenshots, recordings
result/feature-list.md  result/buy-today.md  result/flows.md  result/demo.mp4
prompts/  outputs/  flow.md  replicate.md  checks.md
site/  (built by the delivery-site template; awaiting sign-off banner)
```
The conductor asks cl-8.factory for its creation; until then the work stays in `requests/F-0015/`.

## Questions for Dinis
- The checkout names The Cyber Boardroom Ltd as seller and the site footer SGraph AI Ltd: which name should the pack use?
- The app at dev.send.sgraph.ai is v0.33.50, send.sgraph.ai v0.28.0: which one is "today" for the pack?
- No terms or privacy page is linked (email addresses only): is that as intended for going to market?
