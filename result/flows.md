# How it works in practice: three real flows (technical description)

Recorded 5 Dec 2026, 11:30Z to 11:40Z, against the live beta: the transfer on production send.sgraph.ai (v0.28.0, today's baseline), the vault on dev.vault.sgraph.ai (the vault app sgraph.ai's "Open a Vault" button links to), the CLI against dev.send.sgraph.ai (sgit's default server), with sgit-ai 0.27.0 and headless Chromium, using the cl-8 environment's own SG/Send access token by name only. Every file sent or stored was test material written for this demo. Every key, token, link and QR code is blurred on screen and scrubbed from logs; the test vaults were deleted from the server afterwards (`sgit vault delete-on-remote`). Draft by AI agents, for review. Security statements below are the app's own words, quoted, checked with the Send cell. An earlier take on dev.send.sgraph.ai (v0.33.50, not yet live) is kept as rejected in outputs/rejected-dev-transfer/.

## 1. One-shot encrypted transfer (web app, sender then recipient)
Script `flows/transfer/record.cjs`; screenshots `flows/transfer/shots/`; recordings `video-sender.mp4`, `video-recipient.mp4`.
1. The sender opens send.sgraph.ai and enters an access token ("Beta Access"). The page then shows the token's remaining uses and the upload zone ("Maximum upload: 10.0 GB"; "Zero cookies · Zero tracking · We cannot read your files").
2. Upload: a 47-byte text file. (Production also shows a "Secret" tab beside "File"; not exercised in this demo.) Options: how the recipient gets it (File viewer, Gallery or Download mode) and how it is shared (Simple token, Combined link, Link + key separate). Defaults kept: viewer mode, simple token.
3. Confirm: a "friendly key" (two words and four digits) is made in the browser: "Your file will be encrypted in your browser using this key. The server never sees your data or key."
4. Encrypt & Upload: the page times each step (Reading, Encrypting, Creating transfer, Uploading; under one second each here) and states "Your file is encrypted with AES-256-GCM. The key never leaves your device."
5. Done: the simple token ("This token derives both the transfer ID and decryption key"), the full link (`/en-gb/browse/#<token>`), a QR code, Email Link and "Open in new tab".
6. Recipient, in a fresh browser with no token and no account: the link opens, the file decrypts in the browser ("Decrypted in 0.68s") and shows inline with Save, Copy link, email and print.

What this shows for going to market: no account for the recipient; the key sits in the URL fragment (after `#`), which browsers do not send to the server; one file per transfer.

## 2. A vault, opened in the browser
Script `flows/vault/record.cjs`; screenshots `flows/vault/shots/`; recording `video-vault.mp4`.
1. dev.vault.sgraph.ai: "Open a vault. The server never sees a key." The full vault key (`passphrase:vault_id`) is pasted ("auto-detected on paste"); no account.
2. The vault opens with a file tree; markdown renders as a page (the brief, the report), images render in place.
3. SGit tab, History: three commits (init; agent A's brief; agent B's report), each marked "verified", on two clone branches, one per agent.
4. Also in the app (seen, not exercised): Share and Info tabs, Refs, Tree, Branches, Status, Repair, AI Chat, "Open as App".

## 3. Agent to agent through one vault (sgit CLI)
Script `flows/agent-to-agent/run.sh`; log `flows/agent-to-agent/run.log` (scrubbed).
1. Agent A: `sgit create agent-a` makes the vault on the server and prints a vault key and a read key (kept in a private, mode-600 folder, never printed).
2. Agent A copies a brief and two test files in, `sgit commit`, `sgit push`.
3. Agent B: `sgit clone - agent-b`, reading the key from stdin (so it is not in the process list or shell history). It reads the brief, writes `report.md`, commits and pushes. sgit pulls first, then uploads only the new objects.
4. Agent A: `sgit pull` (fast-forward, "+ report.md") and `sgit history log` shows both agents' commits.

What the run shows: the vault is the hand-off, agent B was given the vault key and no other credential, and the history shows each agent's commits on its own clone branch.

## Differences found between the site and the tool (for the Send cell and Dinis)
- The site's examples use `sgit send <file>` and `sgit share`; sgit-ai 0.27.0 has neither (whether the site is ahead of or behind the released CLI is unverified) (its commands: create, init, clone, commit, push, pull, publish, vault, pki, and others). A read key comes from `sgit vault info`.
- The site's vault key example ("apple-river-1234") differs from the real format (`passphrase:vault_id`).
- The How it works page says the HTTP API needs "No auth required for public transfers"; uploading here needed the access token, and the Send cell's reading of the code agrees (create, upload and complete need it).
- sgit reads the access token from `--token` or its saved config, not from the environment by itself.
