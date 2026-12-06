# SG/Send today: the feature list, with sources

Every line is in the live page's own words, fetched 5 Dec 2026 between 11:24Z and 11:27Z (UTC) with headless Chromium. State is as the page says it: available, beta, coming soon, or stated (a description, not a feature you can try). Nothing here is invented; what no live page states is under **Unknown**. Made by AI agents for review; not yet signed off.

Today's baseline is production: send.sgraph.ai v0.28.0 (cl-8.decisions, 2e15d44). dev.send.sgraph.ai v0.33.50 is listed apart as not yet live. Security claims are the site's own words, shown only as quotes, checked with the Send cell; any under review are left out.

## Left out, under review

- Some of the site's own security statements are under review with the Send cell and are left out of this pack until that review ends. The details are not published here.
- A "Secret" tab (secret sharing) is live in the production app; it was not exercised or described in this demo.

## Exists, from the Send cell (not on a public page)

- Per transfer: a download cap, the payload deleted after the last allowed view, delete by the sender, and an info call that shows status and expiry.
- Uploading needs an access token; receiving needs no account (as the recorded flows showed).
- send.sgit.ai, the Send cell's own static site and client: friendly tokens, expiry and download caps, vault create, open, commit and read-only share.
- sgit pki (sgit-ai 0.27.0): RSA-OAEP-4096 encryption, ECDSA P-256 signing, AES-256-GCM hybrid envelope.

## What you can buy today

| Feature | State | The page's words | Source |
|---|---|---|---|
| Starter Pack: £5, a one-time credit pack, marked 'Available today' | available | "Available today" / "Starter Pack" / "one-time credit pack" / "Start for £5" | sgraph.ai/en-gb/, sgraph.ai/en-gb/pricing/ |
| The Starter Pack covers transfer credits, vault create, push and pull, and the agent API send and receive endpoints | available | "Credits for encrypted file transfers" / "Vault create, push, pull operations" / "Agent API calls (send/receive endpoints)" | sgraph.ai/en-gb/pricing/ |
| At checkout the Starter Pack is 500 encrypted file transfers, credits valid for 3 months; £5.00 or $6.75 | available | "500 encrypted file transfers." / "Credits valid for 3 months." / "£5.00" / "$6.75" | the Starter Pack checkout (sources.json, page id stripe) |
| No subscription; no account required for receiving; only the sender needs credits | available | "No subscription. No account required for receiving." / "Only the sender needs credits." | sgraph.ai/en-gb/, sgraph.ai/en-gb/pricing/ |
| AWS Marketplace AMIs (Playwright Service, SG/Send Server, Tools Suite): coming soon, register interest; pricing to be on the Marketplace listing | coming soon | "Coming soon" / "AWS Marketplace AMIs" / "Pricing on the Marketplace listing page" / "Register Interest" | sgraph.ai/en-gb/pricing/ |
| Enterprise / self-hosted: deploy in your own AWS account; 'your AWS compute costs only (open source)'; by contact | stated | "Enterprise / Self-hosted" / "Pricing: your AWS compute costs only (open source)" / "Talk to us about deployment" | sgraph.ai/en-gb/pricing/ |
| The app is in beta, entered with an access token; an Early Access Programme sign-up is offered | beta | "Beta Access" / "Enter your access token to start sending files." / "Join the Early Access Programme" | dev.send.sgraph.ai/en-gb/ |
| Seller: The Cyber Boardroom Ltd, as the checkout states it; confirmed by Dinis as the legal entity (signed record Site__Agent__Decisions 771a296) | stated | "Powered by SG/Send from The Cyber Boardroom Ltd." | the Starter Pack checkout (sources.json, page id stripe) |

## File transfers

| Feature | State | The page's words | Source |
|---|---|---|---|
| Files are encrypted in the browser with AES-256-GCM before upload | available (security claim: the site's words, quoted) | "Files are encrypted in your browser using AES-256-GCM before they are uploaded." | sgraph.ai/en-gb/ |
| The key is derived from a passphrase (PBKDF2 in the Web Crypto API) and never sent to the server | available (security claim: the site's words, quoted) | "The AES-256-GCM key is derived from your passphrase using PBKDF2 inside" | sgraph.ai/en-gb/security/ |
| The server stores only ciphertext: no file name, no content type | available (security claim: the site's words, quoted) | "What reaches the server is an opaque blob of encrypted bytes. No file name." | sgraph.ai/en-gb/security/ |
| GCM authentication: tampered ciphertext fails to decrypt with an explicit error | available (security claim: the site's words, quoted) | "Tampering with the ciphertext causes decryption to fail with an explicit error" | sgraph.ai/en-gb/security/ |
| Every transfer has an expiry you set; after it, the link stops working (the Send cell found no rule that deletes the stored ciphertext at expiry) | available (security claim: the site's words, quoted) | "Every transfer has a configurable TTL. When it expires, access is revoked" | sgraph.ai/en-gb/security/ |
| Three ways to send: web UI, CLI, HTTP API | available | "Three ways: web UI, CLI, or HTTP API." | sgraph.ai/en-gb/how-it-works/ |
| Agents POST encrypted bytes to /api/transfers/upload and receive a transfer ID | available | "Agents POST encrypted bytes to /api/transfers/upload" | sgraph.ai/en-gb/how-it-works/ |
| One file per transfer; single snapshot, no versioning | available | "One file per transfer" / "None — single snapshot" | sgraph.ai/en-gb/how-it-works/ |
| Receiving needs only the token and passphrase; no account, no login | available | "Yes. Receiving requires only the share token — no account, no login." | sgraph.ai/en-gb/pricing/ |
| The app offers test files and a test folder to try uploads | available | "Test Files" / "To test folder upload, drag any folder from your desktop into the upload zone." | dev.send.sgraph.ai/en-gb/ |
| No analytics, no tracking pixels, no third-party scripts on the page | stated (security claim: the site's words, quoted) | "We collect no analytics, no tracking pixels, and no third-party scripts run on this page." | sgraph.ai/en-gb/ |

## Vaults

| Feature | State | The page's words | Source |
|---|---|---|---|
| A vault: an encrypted, version-controlled collection of files with its own key, history and access | available | "A vault is an encrypted, version-controlled collection of files with its own key, commit history, and access controls." | sgraph.ai/en-gb/vaults/ |
| Every file operation is a commit; full history kept | available | "Every file operation is a commit. The full history is preserved." | sgraph.ai/en-gb/vaults/ |
| Three access modes: browser, CLI (sgit), API | available | "Three access modes: Online, CLI (sgit), API" | sgraph.ai/en-gb/ |
| Browser views: folder view, gallery view, markdown rendering, all client-side | available | "Folder view, gallery view, markdown rendering — in-browser" | sgraph.ai/en-gb/ |
| Two key types: vault key (read-write) and share token (read-only snapshot) | available | "Persistent read-write access." / "Read-only snapshot of the vault at a point in time." | sgraph.ai/en-gb/vaults/ |
| Scoped access: each vault has its own key; revoke by rotating the key | available (security claim: the site's words, quoted) | "Revoke access by rotating the key." | sgraph.ai/en-gb/vaults/ |
| Unlimited files, folders, branches | available | "Unlimited files, folders, branches" | sgraph.ai/en-gb/how-it-works/ |
| _page.json gives richer structured layouts than markdown | available | "_page.json renders richer structured layouts than markdown alone" | sgraph.ai/en-gb/ |
| Vault app: paste a share token or full key, no account, opens in the browser | available | "Have a share token or full key?" / "No account needed · opens instantly" | dev.vault.sgraph.ai/en-gb/ |

## Agents

| Feature | State | The page's words | Source |
|---|---|---|---|
| Three patterns: human to human, agent to human, agent to agent | available | "Human → Human" / "Agent → Human" / "Agent → Agent" | sgraph.ai/en-gb/ |
| Agent to agent: each agent its own vault key; no shared credentials; every action a signed commit | available (security claim: the site's words, quoted) | "Every action is a signed commit." | sgraph.ai/en-gb/ |
| Cryptographic identity: every vault its own key pair; every commit signed | available (security claim: the site's words, quoted) | "Every vault has its own key pair. Every commit is signed." | sgraph.ai/en-gb/ |
| Browser automation: declarative JSON; MITM proxy; secret injection (marked 'Available now') | available | "Declarative JSON — navigate, click, fill, screenshot" / "Secret injection — agent gets capability, not credentials" | sgraph.ai/en-gb/ |
| Code Execution Sandbox: coming soon | coming soon | "Coming soon: Code Execution Sandbox" | sgraph.ai/en-gb/ |
| A library guide: how to set up Claude with sgit | available | "How to Set Up Claude with sgit" | sgraph.ai/en-gb/library/ |

## Deployment and open source

| Feature | State | The page's words | Source |
|---|---|---|---|
| Seven deployment targets: Lambda, Fargate, EC2, Docker, GCP, CLI, self-hosted | stated | "Lambda → Fargate → EC2 → Docker → GCP → CLI → Self-hosted." | sgraph.ai/en-gb/pricing/ |
| Hosted architecture: two Lambda functions, S3, CloudFront | stated | "Two Lambda functions, S3 storage, CloudFront CDN." | sgraph.ai/en-gb/security/ |
| Container image published to Docker Hub | stated | "Container image published to Docker Hub." | sgraph.ai/en-gb/security/ |
| Server code, CLI and deployment pipeline are public | stated | "The server code, the CLI, and the deployment pipeline are all public." | sgraph.ai/en-gb/ |
| Responsible disclosure to security@sgraph.ai, acknowledged within 48 hours; no bug bounty yet | stated | "We will acknowledge your report within 48 hours" | sgraph.ai/en-gb/security/ |

## Browser tools

| Feature | State | The page's words | Source |
|---|---|---|---|
| tools.sgraph.ai: free client-side tools (Chat, OpenRouter, Agentic Loop, SSH Key Generator) | available | "Free browser-based tools that run entirely on your device." / "SSH Key Generator" | tools.sgraph.ai/ |
| Infographic Generator, LLM Chat, Page Layout Renderer, listed on the home page | available | "Infographic Generator" / "LLM Chat" / "Page Layout Renderer" | sgraph.ai/en-gb/ |

## Versions seen

| Feature | State | The page's words | Source |
|---|---|---|---|
| Versions seen: dev app SGraph v0.33.50 (UI v0.3.2); production app v0.28.0 (UI v0.3.2); sgit-ai 0.27.0 used here | stated | "v0.33.50" / "v0.28.0" | dev.send.sgraph.ai/en-gb/, send.sgraph.ai/en-gb/ |

## Unknown (not stated on any live page)

- How many credits one transfer, vault push or API call uses (the pricing page lists what credits cover, not the rate; the checkout says 500 transfers).
- Credit prices beyond the Starter Pack: no other pack is offered on a live page.
- AWS Marketplace prices and dates: 'coming soon', pricing to be on the listing.
- Enterprise terms and support levels: by contact only.
- Terms of service and privacy policy pages: the footer links are email addresses (legal@, privacy@), no page found.
- Limits: maximum file size, storage per vault, default and maximum TTL: not stated on a live page.
- Which company sells: the checkout and the site footer name different companies (both quoted in claim buy-seller, kept in this internal capture); the pack names none until Dinis chooses (counsel condition 1).
- Customers and usage figures: none stated on a live page (the use cases are described, not attributed).
- Uptime, SLA, data region: not stated.

## Seen in the product, not on a public page

From the real flows on 5 Dec 2026 (flows/, screenshots in flows/*/shots/): the transfer on production send.sgraph.ai v0.28.0; the vault on dev.vault.sgraph.ai, the vault app sgraph.ai's own "Open a Vault" button links to; sgit-ai 0.27.0, whose default server is dev.send.sgraph.ai.

- The send app, once a token is entered, says "Maximum upload: 10.0 GB" and shows a five-step flow: Upload, Options, Confirm, Encrypt & Upload, Done.
- Three ways for the recipient: File viewer mode, Gallery mode, Download mode; three ways to share: Simple token, Combined link, Link + key separate.
- A "friendly key" of two words and four digits ("320 words × 320 words × 10,000 ≈ 1 billion combinations", the app's words); a full link, a QR code, and an Email Link button.
- The token panel shows how many uses the access token has left (the number is not published here).
- The recipient page decrypted the test file in under a second ("Decrypted in 0.68s" on production) with Save, Copy link, email and print buttons.
- The vault app shows Files, SGit (History, Refs, Tree, Branches, Status, Repair) and Settings, an AI Chat panel and "Open as App"; each commit is marked "verified".
- sgit-ai 0.27.0 (its help, 5 Dec) has no `send` or `share` command, though the site's examples show `sgit send` and `sgit share`; whether the site is ahead of or behind the released CLI is unverified. Vault keys are `passphrase:vault_id`, and `sgit vault info` gives a read key for read-only access.
- The send app is v0.28.0 on send.sgraph.ai (today) and v0.33.50 on dev.send.sgraph.ai (not yet live). Both showed the same five steps here.
