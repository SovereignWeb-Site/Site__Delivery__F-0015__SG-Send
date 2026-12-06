"""F-0015 claims: every feature and buyable item, each with the live page's own words.
Run from requests/F-0015: python3 src/claims.py  -> writes sources.json and checks every quote is in the fetched text."""
import json, re, sys, glob

T = "sources/text/"
P = {  # page id: (url, text file)
 "send-dev": ("https://dev.send.sgraph.ai/en-gb/", T+"dev_send_sgraph_ai_en_gb_.txt"),
 "send-prod": ("https://send.sgraph.ai/en-gb/", T+"send_sgraph_ai_en_gb_.txt"),
 "home": ("https://sgraph.ai/en-gb/", T+"sgraph_ai_en_gb_.txt"),
 "how": ("https://sgraph.ai/en-gb/how-it-works/", T+"sgraph_ai_en_gb_how_it_works_.txt"),
 "vaults": ("https://sgraph.ai/en-gb/vaults/", T+"sgraph_ai_en_gb_vaults_.txt"),
 "security": ("https://sgraph.ai/en-gb/security/", T+"sgraph_ai_en_gb_security_.txt"),
 "pricing": ("https://sgraph.ai/en-gb/pricing/", T+"sgraph_ai_en_gb_pricing_.txt"),
 "faq": ("https://sgraph.ai/en-gb/pricing/", T+"sgraph_ai_en_gb_pricing_faq.txt"),
 "library": ("https://sgraph.ai/en-gb/library/", T+"sgraph_ai_en_gb_library_.txt"),
 "vault-app": ("https://dev.vault.sgraph.ai/en-gb/", T+"dev_vault_sgraph_ai_en_gb_.txt"),
 "tools": ("https://tools.sgraph.ai/", T+"tools_sgraph_ai_.txt"),
 "dev": ("https://sgraph.ai/en-gb/dev/", T+"sgraph_ai_en_gb_dev_.txt"),
 "stripe": ("https://buy.stripe.com/fZu8wHdv23nN1Z85jn5os02", T+"buy_stripe_com_fZu8wHdv23nN1Z85jn5os02.txt"),
}

# (id, group, plain claim, [(page, exact quote)], state)  state: available | coming soon | beta | stated
C = [
 # what you can buy today
 ("buy-starter", "buy", "Starter Pack: £5, a one-time credit pack, marked 'Available today'", [("pricing","Available today"),("pricing","Starter Pack"),("pricing","one-time credit pack"),("home","Start for £5")], "available"),
 ("buy-starter-includes", "buy", "The Starter Pack covers transfer credits, vault create, push and pull, and the agent API send and receive endpoints", [("pricing","Credits for encrypted file transfers"),("pricing","Vault create, push, pull operations"),("pricing","Agent API calls (send/receive endpoints)")], "available"),
 ("buy-starter-terms", "buy", "At checkout the Starter Pack is 500 encrypted file transfers, credits valid for 3 months; £5.00 or $6.75", [("stripe","500 encrypted file transfers."),("stripe","Credits valid for 3 months."),("stripe","£5.00"),("stripe","$6.75")], "available"),
 ("buy-seller", "buy", "The checkout names the seller as The Cyber Boardroom Ltd; the site footer says SGraph AI Ltd", [("stripe","Powered by SG/Send from The Cyber Boardroom Ltd."),("home","© 2026 SGraph AI Ltd.")], "stated"),
 ("buy-no-sub", "buy", "No subscription; no account required for receiving; only the sender needs credits", [("home","No subscription. No account required for receiving."),("faq","Only the sender needs credits.")], "available"),
 ("buy-marketplace", "buy", "AWS Marketplace AMIs (Playwright Service, SG/Send Server, Tools Suite): coming soon, register interest; pricing to be on the Marketplace listing", [("pricing","Coming soon"),("pricing","AWS Marketplace AMIs"),("pricing","Pricing on the Marketplace listing page"),("pricing","Register Interest")], "coming soon"),
 ("buy-enterprise", "buy", "Enterprise / self-hosted: deploy in your own AWS account; 'your AWS compute costs only (open source)'; by contact", [("pricing","Enterprise / Self-hosted"),("pricing","Pricing: your AWS compute costs only (open source)"),("pricing","Talk to us about deployment")], "stated"),
 ("buy-beta", "buy", "The app is in beta, entered with an access token; an Early Access Programme sign-up is offered", [("send-dev","Beta Access"),("send-dev","Enter your access token to start sending files."),("send-dev","Join the Early Access Programme")], "beta"),
 # transfers
 ("t-encrypt", "transfers", "Files are encrypted in the browser with AES-256-GCM before upload", [("home","Files are encrypted in your browser using AES-256-GCM before they are uploaded.")], "available"),
 ("t-key", "transfers", "The key is derived from a passphrase (PBKDF2 in the Web Crypto API) and never sent to the server", [("security","The AES-256-GCM key is derived from your passphrase using PBKDF2 inside")], "available"),
 ("t-ciphertext", "transfers", "The server stores only ciphertext: no file name, no content type", [("security","What reaches the server is an opaque blob of encrypted bytes. No file name.")], "available"),
 ("t-gcm", "transfers", "GCM authentication: tampered ciphertext fails to decrypt with an explicit error", [("security","Tampering with the ciphertext causes decryption to fail with an explicit error")], "available"),
 ("t-ttl", "transfers", "Every transfer has an expiry you set; after it, the link stops working (the Send cell found no rule that deletes the stored ciphertext at expiry)", [("security","Every transfer has a configurable TTL. When it expires, access is revoked")], "available"),
 ("t-ip", "transfers", "IP addresses hashed with SHA-256 and a daily rotating salt", [("security","IP addresses are hashed with SHA-256 and a daily rotating salt before any storage.")], "available"),
 ("t-ways", "transfers", "Three ways to send: web UI, CLI, HTTP API", [("how","Three ways: web UI, CLI, or HTTP API.")], "available"),
 ("t-api", "transfers", "Agents POST encrypted bytes to /api/transfers/upload and receive a transfer ID", [("how","Agents POST encrypted bytes to /api/transfers/upload")], "available"),
 ("t-one-file", "transfers", "One file per transfer; single snapshot, no versioning", [("how","One file per transfer"),("how","None — single snapshot")], "available"),
 ("t-receive", "transfers", "Receiving needs only the token and passphrase; no account, no login", [("faq","Yes. Receiving requires only the share token — no account, no login.")], "available"),
 ("t-testfiles", "transfers", "The app offers test files and a test folder to try uploads", [("send-dev","Test Files"),("send-dev","To test folder upload, drag any folder from your desktop into the upload zone.")], "available"),
 ("t-analytics", "transfers", "No analytics, no tracking pixels, no third-party scripts on the page", [("home","We collect no analytics, no tracking pixels, and no third-party scripts run on this page.")], "stated"),
 # vaults
 ("v-what", "vaults", "A vault: an encrypted, version-controlled collection of files with its own key, history and access", [("vaults","A vault is an encrypted, version-controlled collection of files with its own key, commit history, and access controls.")], "available"),
 ("v-commit", "vaults", "Every file operation is a commit; full history kept", [("vaults","Every file operation is a commit. The full history is preserved.")], "available"),
 ("v-access", "vaults", "Three access modes: browser, CLI (sgit), API", [("home","Three access modes: Online, CLI (sgit), API")], "available"),
 ("v-views", "vaults", "Browser views: folder view, gallery view, markdown rendering, all client-side", [("home","Folder view, gallery view, markdown rendering — in-browser")], "available"),
 ("v-keys", "vaults", "Two key types: vault key (read-write) and share token (read-only snapshot)", [("vaults","Persistent read-write access."),("vaults","Read-only snapshot of the vault at a point in time.")], "available"),
 ("v-scoped", "vaults", "Scoped access: each vault has its own key; revoke by rotating the key", [("vaults","Revoke access by rotating the key.")], "available"),
 ("v-branches", "vaults", "Unlimited files, folders, branches", [("how","Unlimited files, folders, branches")], "available"),
 ("v-page", "vaults", "_page.json gives richer structured layouts than markdown", [("home","_page.json renders richer structured layouts than markdown alone")], "available"),
 ("v-open", "vaults", "Vault app: paste a share token or full key, no account, opens in the browser", [("vault-app","Have a share token or full key?"),("vault-app","No account needed · opens instantly")], "available"),
 # agents
 ("a-patterns", "agents", "Three patterns: human to human, agent to human, agent to agent", [("home","Human → Human"),("home","Agent → Human"),("home","Agent → Agent")], "available"),
 ("a-a2a", "agents", "Agent to agent: each agent its own vault key; no shared credentials; every action a signed commit", [("home","Every action is a signed commit.")], "available"),
 ("a-identity", "agents", "Cryptographic identity: every vault its own key pair; every commit signed", [("home","Every vault has its own key pair. Every commit is signed.")], "available"),
 ("a-browser", "agents", "Browser automation: declarative JSON; MITM proxy; secret injection (marked 'Available now')", [("home","Declarative JSON — navigate, click, fill, screenshot"),("home","Secret injection — agent gets capability, not credentials")], "available"),
 ("a-sandbox", "agents", "Code Execution Sandbox: coming soon", [("home","Coming soon: Code Execution Sandbox")], "coming soon"),
 ("a-claude", "agents", "A library guide: how to set up Claude with sgit", [("library","How to Set Up Claude with sgit")], "available"),
 # deploy and open source
 ("d-targets", "deploy", "Seven deployment targets: Lambda, Fargate, EC2, Docker, GCP, CLI, self-hosted", [("pricing","Lambda → Fargate → EC2 → Docker → GCP → CLI → Self-hosted.")], "stated"),
 ("d-arch", "deploy", "Hosted architecture: two Lambda functions, S3, CloudFront", [("security","Two Lambda functions, S3 storage, CloudFront CDN.")], "stated"),
 ("d-docker", "deploy", "Container image published to Docker Hub", [("security","Container image published to Docker Hub.")], "stated"),
 ("d-open", "deploy", "Server code, CLI and deployment pipeline are public", [("home","The server code, the CLI, and the deployment pipeline are all public.")], "stated"),
 ("d-disclosure", "deploy", "Responsible disclosure to security@sgraph.ai, acknowledged within 48 hours; no bug bounty yet", [("security","We will acknowledge your report within 48 hours")], "stated"),
 # tools
 ("tools", "tools", "tools.sgraph.ai: free client-side tools (Chat, OpenRouter, Agentic Loop, SSH Key Generator)", [("tools","Free browser-based tools that run entirely on your device."),("tools","SSH Key Generator")], "available"),
 ("tools-home", "tools", "Infographic Generator, LLM Chat, Page Layout Renderer, listed on the home page", [("home","Infographic Generator"),("home","LLM Chat"),("home","Page Layout Renderer")], "available"),
 # versions
 ("ver", "versions", "Versions seen: dev app SGraph v0.33.50 (UI v0.3.2); production app v0.28.0 (UI v0.3.2); sgit-ai 0.27.0 used here", [("send-dev","v0.33.50"),("send-prod","v0.28.0")], "stated"),
]

UNKNOWN = [
 "How many credits one transfer, vault push or API call uses (the pricing page lists what credits cover, not the rate; the checkout says 500 transfers).",
 "Credit prices beyond the Starter Pack: no other pack is offered on a live page.",
 "AWS Marketplace prices and dates: 'coming soon', pricing to be on the listing.",
 "Enterprise terms and support levels: by contact only.",
 "Terms of service and privacy policy pages: the footer links are email addresses (legal@, privacy@), no page found.",
 "Limits: maximum file size, storage per vault, default and maximum TTL: not stated on a live page.",
 "Which company sells: the checkout and the site footer name different companies (both quoted in claim buy-seller, kept in this internal capture); the pack names none until Dinis chooses (counsel condition 1).",
 "Customers and usage figures: none stated on a live page (the use cases are described, not attributed).",
 "Uptime, SLA, data region: not stated.",
]

def norm(s): return re.sub(r"\s+", " ", s).strip()
texts = {k: norm(open(f).read()) for k, (u, f) in P.items()}
fetched = {k: re.search(r"FETCHED:? (\S+)", open(f).read()).group(1) for k, (u, f) in P.items()}
bad = []
out = []
for cid, g, claim, qs, state in C:
    src = []
    for page, q in qs:
        if norm(q) not in texts[page]: bad.append((cid, page, q))
        src.append({"url": P[page][0], "text": P[page][1], "fetched": fetched[page], "quote": q})
    out.append({"id": cid, "group": g, "claim": claim, "state": state, "sources": src})
doc = {"request": "F-0015",
 "rule": "Every claim below is in the live page's own words, fetched on the date given; anything not on a live page is in 'unknown', never guessed. No price, plan, customer or feature invented.",
 "fetched_by": "cl-8.services.sgsend@dinis gen 1 (https://claude.ai/code/session_015gaHdeJi3tqqGV7rbTKotz), Playwright Chromium, text read through shadow DOM (the site uses web components), saved in sources/text; full-page screenshots in sources/shots",
 "pages": [{"id": k, "url": u, "text": f, "fetched": fetched[k]} for k, (u, f) in P.items()],
 "claims": out, "unknown": UNKNOWN}
json.dump(doc, open("sources.json", "w"), indent=1, ensure_ascii=False)
print(f"{len(out)} claims, {sum(len(c['sources']) for c in out)} quotes, {len(bad)} not found")
for b in bad: print("NOT FOUND", b)
sys.exit(1 if bad else 0)
