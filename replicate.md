# Make F-0015 again

Needs: Node 18+ with Playwright and Chromium, Python 3 with Pillow and numpy, ffmpeg, `pip install sgit-ai==0.27.0`, the Inter font, and an SG/Send access token in the environment as `SG_SEND_ACCESS_TOKEN` (never printed or written; the scripts read it by name).

From `requests/F-0015/` (or the delivery repository's root):

1. **Capture.** `node src/capture/crawl.cjs <dir>` (dev.send.sgraph.ai/en-gb/ and the pages it links, two levels), `node src/capture/crawl2.cjs <dir> <extra urls...>` (dev.vault.sgraph.ai, tools.sgraph.ai, sgraph.ai/en-gb/dev/, the Starter Pack checkout) and `node src/capture/faq.cjs` (the pricing FAQ answers); copy the text into `sources/text/`. Then `python3 src/claims.py`: it rewrites `sources.json` and fails if any quote is no longer on its page (that is how you see what changed on the site).
2. **Work folder.** Outside any repository: `mkdir -p work/private && chmod 700 work/private`, put test files only in `work/seed/` (a brief, a note, an image).
3. **Agent to agent.** `cd work && bash <path>/flows/agent-to-agent/run.sh > run.log`; the log is already scrubbed (`flows/tools/scrub.py`).
4. **Transfer.** `node <path>/flows/transfer/record.cjs ../rec-transfer ./a-test-file.txt` (production by default; `SEND_BASE=https://dev.send.sgraph.ai` for dev).
5. **Vault.** `node <path>/flows/vault/record.cjs ../rec-vault` (uses the vault from step 3).
6. **Check before keeping.** Look at every screenshot; extract the video frames with ffmpeg and check the key, token, link and QR areas are blurred in every frame (flow.md steps 6 and 7 say how it was done here); grep the folder for every entry in `private/redact.txt`. Then delete the test vaults: `sgit vault delete-on-remote --yes` in each.
7. **Pack.** Convert recordings to H.264 into `flows/*/`, then `python3 src/make_demo.py` (writes `result/demo.mp4`) and `python3 src/feature_list.py` (writes `result/feature-list.md`). `result/buy-today.md` and `result/flows.md` are written by hand from `sources.json` and the runs.

The site changes; a run on another day gives other quotes and versions. That is expected: the capture is dated.
