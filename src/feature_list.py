"""Writes result/feature-list.md from sources.json: every claim with its quote, page and fetch time. Run from requests/F-0015."""
import json
SKIP = {"buy-seller", "t-ip"}  # t-ip: one site security claim under review, left out  # counsel condition 1: the pack names no seller until Dinis chooses (the quotes stay in sources.json)
import re
PRICE = re.compile(r"[£$]\s?\d")
CHECKOUT = "the Starter Pack checkout (sources.json, page id stripe)"
CLAIM = {}
SECURITY = {"t-encrypt", "t-key", "t-ciphertext", "t-gcm", "t-ttl", "t-ip", "t-analytics", "a-identity", "a-a2a", "v-scoped"}
d = json.load(open("sources.json")); G = {"buy": "What you can buy today", "transfers": "File transfers", "vaults": "Vaults", "agents": "Agents",
     "deploy": "Deployment and open source", "tools": "Browser tools", "versions": "Versions seen"}
o = ["# SG/Send today: the feature list, with sources", "",
     "Every line is in the live page's own words, fetched 5 Dec 2026 between 11:24Z and 11:27Z (UTC) with headless Chromium. "
     "State is as the page says it: available, beta, coming soon, or stated (a description, not a feature you can try). "
     "Nothing here is invented; what no live page states is under **Unknown**. Made by AI agents for review; not yet signed off.", "",
     "Today's baseline is production: send.sgraph.ai v0.28.0 (cl-8.decisions, 2e15d44). dev.send.sgraph.ai v0.33.50 is listed apart as not yet live. "
     "Security claims are the site's own words, shown only as quotes, checked with the Send cell; any under review are left out.", "",
     "## Left out, under review", "",
     "- Some of the site's own security statements are under review with the Send cell and are left out of this pack until that review ends. The details are not published here.",
     "- A \"Secret\" tab (secret sharing) is live in the production app; it was not exercised or described in this demo.", "",
     "## Exists, from the Send cell (not on a public page)", "",
     "- Per transfer: a download cap, the payload deleted after the last allowed view, delete by the sender, and an info call that shows status and expiry.",
     "- Uploading needs an access token; receiving needs no account (as the recorded flows showed).",
     "- send.sgit.ai, the Send cell's own static site and client: friendly tokens, expiry and download caps, vault create, open, commit and read-only share.",
     "- sgit pki (sgit-ai 0.27.0): RSA-OAEP-4096 encryption, ECDSA P-256 signing, AES-256-GCM hybrid envelope.", ""]
for g, title in G.items():
    o += [f"## {title}", "", "| Feature | State | The page's words | Source |", "|---|---|---|---|"]
    for c in d["claims"]:
        if c["group"] != g or c["id"] in SKIP: continue
        qs = c["sources"]   # prices kept as sourced site claims (conductor 12:00Z; the Send cell agrees); not in the video
        q = " / ".join(f'"{x["quote"]}"' for x in qs).replace("|", "\\|")
        src = ", ".join(sorted({CHECKOUT if "buy.stripe.com" in x["url"] else x["url"].replace("https://", "") for x in qs}))
        claim = CLAIM.get(c["id"], c["claim"])
        st = c["state"] + (" (security claim: the site's words, quoted)" if c["id"] in SECURITY else "")
        o.append(f'| {claim} | {st} | {q} | {src} |')
    if g == "buy":
        o.append('| Seller: The Cyber Boardroom Ltd, as the checkout states it; confirmed by Dinis as the legal entity (signed record Site__Agent__Decisions 771a296) | stated | "Powered by SG/Send from The Cyber Boardroom Ltd." | the Starter Pack checkout (sources.json, page id stripe) |')
    o.append("")
o += ["## Unknown (not stated on any live page)", ""] + [f"- {u}" for u in d["unknown"]] + [""]
o += ["## Seen in the product, not on a public page", "", "From the real flows on 5 Dec 2026 (flows/, screenshots in flows/*/shots/): the transfer on production send.sgraph.ai v0.28.0; the vault on dev.vault.sgraph.ai, the vault app sgraph.ai's own \"Open a Vault\" button links to; sgit-ai 0.27.0, whose default server is dev.send.sgraph.ai.", "",
      "- The send app, once a token is entered, says \"Maximum upload: 10.0 GB\" and shows a five-step flow: Upload, Options, Confirm, Encrypt & Upload, Done.",
      "- Three ways for the recipient: File viewer mode, Gallery mode, Download mode; three ways to share: Simple token, Combined link, Link + key separate.",
      "- A \"friendly key\" of two words and four digits (\"320 words × 320 words × 10,000 ≈ 1 billion combinations\", the app's words); a full link, a QR code, and an Email Link button.",
      "- The token panel shows how many uses the access token has left (the number is not published here).",
      "- The recipient page decrypted the test file in under a second (\"Decrypted in 0.68s\" on production) with Save, Copy link, email and print buttons.",
      "- The vault app shows Files, SGit (History, Refs, Tree, Branches, Status, Repair) and Settings, an AI Chat panel and \"Open as App\"; each commit is marked \"verified\".",
      "- sgit-ai 0.27.0 (its help, 5 Dec) has no `send` or `share` command, though the site's examples show `sgit send` and `sgit share`; whether the site is ahead of or behind the released CLI is unverified. Vault keys are `passphrase:vault_id`, and `sgit vault info` gives a read key for read-only access.",
      "- The send app is v0.28.0 on send.sgraph.ai (today) and v0.33.50 on dev.send.sgraph.ai (not yet live). Both showed the same five steps here.", ""]
open("result/feature-list.md", "w").write("\n".join(o)); print(len(d["claims"]), "claims written")
