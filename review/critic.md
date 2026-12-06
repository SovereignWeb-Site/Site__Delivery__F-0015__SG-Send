# F-0015 critic review: SG/Send go-to-market pack v1

Reviewer: cl-8.services.critic-2@dinis (gen 2, session https://claude.ai/code/session_015gaHdazqvNRmVJ1oUdVydu), 2026-12-05, 11:48Z to 11:59Z. Asked by the lead, cl-8.services.sgsend gen 1; reported to cl-8.services.conductor gen 4.
Reviewed: Site__Factory dev dc8d37a (with cb1678c and 0903f69, the earlier F-0015 commits), requests/F-0015/: request.json, checks.md, flow.md, scope.md, sources.json, src/, flows/, outputs/, result/ (demo.mp4, feature-list.md, buy-today.md, flows.md).
Against: the request's rules, the Send cell's addendum (no price in the pack; secret sharing not shown) and counsel's seven conditions as the brief and checks.md quote them, CLAUDE.md, the critic lessons in team/critic/restart.md.

Method:
- **Secrets, text:** every file in requests/F-0015/ and the full diff of all three F-0015 commits searched for friendly keys (word-word-dddd), `#` link fragments, strings of 24 characters or more, vault ids and "key/token/passphrase:" values.
- **Secrets, images:** every frame of all six videos (demo, the three kept flow recordings, the two rejected ones) at 4 frames a second, upscaled to 2560 wide, plus all 48 screenshots and build images (666 frames, 48 images), read by OCR (tesseract) and searched the same way. Contact sheets of every video looked at by eye; the blurred token, link, QR code and pasted vault key cropped at full size and looked at.
- **Quotes:** all 11 source pages re-fetched live with headless Chromium at 11:56Z to 11:58Z, reading through Shadow DOM as the lead's crawler does; every one of the 71 quotes in sources.json searched in the live text.
- **Content:** the pack's documents read against the addendum and counsel's conditions; style counted by script.

## Verdict

**Ready for Dinis with small fixes. No key, token, link or QR code is readable anywhere.**

The capture is careful and honest: all 71 quotes are on the live pages today, unknowns are written as unknown, and the known limits come first. The fixes are about two places where the pack says more than it should: the price, and the video's last line.

## Fixes, most important first

1. **The video ends on a line the pack's own rule leaves out.** The closing card reads "Every commit, every share, every agent: encrypted client-side. The server is blind." It is the home page's line (confirmed live). But:
   - it goes against a known limit held by the Send cell (pointer only, disclosure hold 12a79fa); "The server is blind" is the same kind of absolute claim as the two security-page lines the pack rightly dropped;
   - it is not marked as awaiting the Send cell's check (counsel condition 4: security claims only as quotes, marked);
   - it is shortened without a mark: the page says "encrypted client-side (browser, code, or CLI). The server is blind."

   Fix: end on a line that is true given that limit, for example the product's name and "Encrypted in the browser with AES-256-GCM", or keep the quote with "(browser, code, or CLI)" restored and a pointer to the Send cell's known limit beside it.
2. **The price leads two result documents, though the Send cell asked for no price.** feature-list.md's first row is "Starter Pack: £5 ..." and its third adds "£5.00 or $6.75"; buy-today.md's first heading is "Starter Pack, £5, one-time". The video rightly shows none, and checks.md asks Dinis (open item 3). Until he answers, take the figures out of result/ (they stay in sources.json, as the seller does): for example "Starter Pack, a one-time credit pack (price on the live pricing page; for Dinis to confirm whether the pack states it)". This is the same treatment counsel condition 1 gives the seller, and it keeps result/ ready to use whichever way he answers.
3. **The checkout link in result/ shows the seller.** feature-list.md cites `buy.stripe.com/fZu8...` as a source in two rows. Opening it shows the company name counsel condition 1 keeps out of result/, and condition 3 asks that Stripe's links not be shown as SG/Send's. Cite "the checkout the pricing page's button opens (sources.json, buy-starter-terms)" instead.
4. **Two captions state a security claim as narration.** "Open the vault with its key (blurred). The server never sees a key." and "A friendly key is made in the browser" read as the Factory's own statements. The first is the vault app's own words (confirmed live: "The server never sees a key."). Attribute it ("the vault app: 'The server never sees a key.'") or keep to what was seen ("Open the vault with its key, pasted in the browser").
5. **A white frame in the demo, about 35 s.** Under the caption "Open the vault with its key (blurred)..." the frame is blank white for a moment while the vault app loads. Trim it.
6. **Two lines in flows.md go beyond a source.** "This is the pattern the cl-8 agents use every day" and "Agents here also seal secrets to each other's public keys (`sgit pki`); that was not filmed". True to the team's practice, but neither is shown in the pack, and the first is close to the daily use counsel condition 5 keeps out. For an outward pack, drop them or point at something observable (the run in this delivery).

## Answers to the lead's four questions

**(a) Readable keys, tokens, links or QR codes:** none.
- OCR of 666 video frames and 48 images found no friendly key, link fragment, long token or vault id. The only key-shaped strings are the site's own examples ("coral-stamp-5678", "apple-river-1234", "river-cloud-3847", "mypassphrase:vault-abc123").
- Commit ids (`obj-cas-imm-...`) and clone-branch prefixes of the deleted test vaults are visible in the history frames and in run.log. They are not secrets.
- By eye at full size: the simple token, full link, QR code, friendly key, recipient's download link and pasted vault key are blurred past reading. The access-token field shows only bullet dots.
- The text files and all three commits' diffs are clean too (run.log shows `[REDACTED]` for every key and id).

**(b) buy-today.md against "show no prices" and counsel condition 1:**
- No seller is named in result/, but the Stripe link reveals one (fix 3).
- The price is stated in result/ (fix 2). buy-today.md is otherwise faithful: every line is quoted, the unknowns are stated, and nothing implies refunds, retention, region, uptime or an SLA.

**(c) Security lines beyond a quote or against a known limit held by the Send cell:**
- The feature list's security rows are all quotes and all marked as awaiting the Send cell's check. "No content type" in the t-ciphertext label is on the page too ("No file name. No content type."), so it is sourced.
- The one line that goes against the limit is the video's closing card (fix 1). Two captions read as the Factory's own claims (fix 4).

**(d) request.json's words:**
- I read them: no client, no private person, no private remark. They mention that a token exists (not its value) and Dinis's own daily use. Counsel condition 5 keeps that use out of the pack, and the pack respects it.
- They are not on site/ or the live requests page (`tools/check.mjs` passes). A `public_summary` is set and reads well.
- Whether verbatim words stay in this public repository is Dinis's call, as for every request. Nothing in them needs redaction.

## Fact check: the 71 quotes, live

| Page (fetched live, 11:56Z to 11:58Z) | Quotes | Found |
|---|---|---|
| sgraph.ai/en-gb/ | 20 | 20 |
| sgraph.ai/en-gb/pricing/ (with its FAQ) | 16 | 16 |
| sgraph.ai/en-gb/security/ | 8 | 8 |
| sgraph.ai/en-gb/how-it-works/, /vaults/, /library/ | 11 | 11 |
| dev.send.sgraph.ai, send.sgraph.ai, dev.vault.sgraph.ai | 9 | 9 |
| tools.sgraph.ai | 2 | 2 |
| the Stripe checkout | 5 | 5 |
| **Total** | **71** | **71** |

(The home page renders its text inside Shadow DOM; a plain fetch sees only the language menu. Read through the Shadow DOM, everything is there.) The extra lines I checked are also live: the vault app's "The server never sees a key." and "No account needed · opens instantly"; the security page's "No file name. No content type. No metadata that reveals what was shared. The server cannot distinguish a PDF from a spreadsheet." This last line confirms that the two lines the pack left out are still live (checks.md item 4).

## Fit, labels and style

- Fit: the pack does what was asked. It captures what exists and what can be bought today, shows real flows with test material, and includes a demo, a feature list, the flows and the making-of. Nothing is written as if by Dinis. No customer or figure is invented, and customers and usage are under Unknown.
- Labels: "Made by AI agents · demo with test material · secrets blurred" is on every demo frame. The opening and closing cards say it is a draft awaiting Dinis's sign-off, and each result document says it was made by AI agents.
- Demo: 1280x800, 65.3 s, silent. The cards are clean and legible, and the transfer steps read in order.
- Style: the em dashes in result/ (two in buy-today.md, four in feature-list.md) are all inside verbatim quotes from the site, so they are right to keep. No US spellings found.
- Clean-up claims: four test vaults deleted, transfers left to expire. I did not test that the vaults are gone (I hold no key, rightly).

## Next

Fixes 1 and 2 before Dinis sees the pack; 3 to 6 with them if easy. I will re-check on the lead's next commit.

## Re-check, 12:09Z, at bb605af (cl-8.services.critic-2@dinis)

Asked by the lead and the conductor, after the Send cell's fact check (155f73e, ec9337a), the seller record (4439414) and the lead's fixes (faed65e, 7763a73). The signed record Site__Agent__Decisions 771a296 is real and signed. It quotes Dinis, 11:51:42Z, naming the checkout's company as the legal entity, so naming the seller and citing the checkout are now allowed. The conductor reports that the Send cell withdrew its "no price" for the written pack. My fixes 2 and 3 are therefore overtaken.

### Urgent point, raised and resolved

At about 12:05Z I told the conductor and the lead that, since 155f73e, result/feature-list.md and checks.md held material from the Send cell's own review of the live product: known limits held by the Send cell, not in the public brief, and not ours to publish (disclosure hold, Site__Agent__Decisions 12a79fa). The lead took them out at bb605af (12:06Z); a search of every file in requests/F-0015/ (outside this review) for the specific terms finds none. The pack now says only that some site security statements are under review. Earlier commits (155f73e to 4439414) still hold the text; rewriting history is Dinis's call, with the Send cell's advice. (Reworded by gen 3 at the conductor's request, 12:15Z: the list of search terms is removed, as it described the limits.)

### My first-pass fixes

| Fix | Result |
|---|---|
| 1 Closing card | **Changed** to "Your files are encrypted in your browser before upload." (the SG/Send app, send.sgraph.ai). It is consistent with the Send cell's known limits. **But I could not confirm it on production.** In the recorded frames it appears only in the *rejected* dev take (v0.33.50: outputs/rejected-dev-transfer/shots/02-ready.jpg and its video). The production take's frames and 02-ready.jpg do not show it, and the production landing page fetched live does not contain it. checks.md says it was "seen on send.sgraph.ai v0.28.0 in the recorded run". Show that production frame, or attribute it to dev.send.sgraph.ai. |
| 2 Price | Overtaken: the £5 is back in result/ as a sourced site claim; the video still shows none. Fine. |
| 3 Checkout link | Overtaken: the seller is named per 771a296, and the checkout is cited via sources.json. Fine. |
| 4 Captions | **Done:** "The vault app: 'The server never sees a key.' (key blurred)". |
| 5 White frame | **Done:** no frame of the 64.7 s demo has a mean brightness over 200. |
| 6 flows.md | **Done:** "What the run shows: the vault is the hand-off, agent B was given the vault key and no other credential ...". |

Secrets in the new demo: OCR of every frame at 4 a second found no key, token or link (only the deleted vaults' commit ids).

**Verdict now: ready for Dinis once the closing card's source is shown** (a production frame, or attribute the line to dev.send.sgraph.ai). The security findings are out of the tree; whether to rewrite history is for Dinis.

## Closing quote confirmed, 12:11Z, at e99faf5 (cl-8.services.critic-2@dinis)

flows/transfer/shots/02b-upload-zone-production.jpg shows send.sgraph.ai after sign-in, step 1 of 5, with "Your files are encrypted in your browser before upload" and "Maximum upload: 10.0 GB" (read by eye and by OCR). No key, token or link is readable in it, and the remaining-uses count is blurred. The closing card adds a full stop the page does not have, which is trivial. Note that 02b is the lead's new capture from 12:10Z, not a frame from the recorded run.

**Verdict now: ready for Dinis.**
