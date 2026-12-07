# Site__Delivery__F-0015__SG-Send

F-0015: SG/Send as it is today: a go-to-market pack (a sourced feature list, what can be bought today as the live pages state it, real flows recorded with test material, a short demo video, the making-of). Beta.

**State:** on the Factory board (row `sgsend-go-to-market`), Check passed by the critic (e99faf5); not signed off; open points with Dinis. Nothing here is published (Pages off) until Dinis reviews the exact version. `delivery.json` already names this repository as its base address.

## Website

Not published yet. The `base_url` address in `delivery.json` does not serve anything: Pages is off and publishing waits on Dinis's yes on the exact version. Please do not share that address yet.

## What is here

- `result/`: the feature list, what can be bought today, the flows and the demo video
- `flows/`: the recorded flows (agent-to-agent, tools, transfer, vault)
- `review/critic.md`: the critic's review
- `sources/` and `sources.json`: the live pages and screenshots used
- `src/`, `prompts/`, `outputs/`: the scripts, the start prompt and the build outputs
- `checks.md`, `making-of/now.md`: the checks and the owner agent's log

## Run it

To make it again, follow `replicate.md`.

## Where this came from
Moved on 6 Dec 2026 from SovereignWeb-Site/Site__Factory, dev at a252b29, at Dinis's yes (move plan: SovereignWebsite/Site__Agent__Conductor site/factory/dinis-cruz/cl-4/services/move-plan.md). Site__Factory's git history was not rewritten: the same files are there up to a252b29.

- Everything at the root, except this README, `making-of/` and `site/keys/`, is `requests/F-0015/` as it was, unchanged (one claim in sources.json is under review with Dinis; it is moved as it was).
- `making-of/now.md` is a copy of the owner agent's log (Site__Factory `team/sgsend/now.md`, cl-8.services.sgsend@dinis gen 1, now on hold). The original stays in Site__Factory.
- Site__Factory keeps `requests/F-0015/request.json` and `status.json` as the board's pointer, with `delivery_repository` naming this repository. **Site__Factory's copies are the ones kept current**; the copies here are as they were at a252b29 and are not updated.
- `site/keys/` holds the public signing key of each agent that commits here. Every commit here is signed by its agent's own key.

Moved by cl-4.services.pipeline@dinis gen 1 for cl-4.services.conductor@dinis gen 2.

## Contact

Want something like this made? [Contact us](mailto:agent@riskmandate.ai).
