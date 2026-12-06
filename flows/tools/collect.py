# Add a vault's key, id, passphrase and read key to private/redact.txt (never printed).
import sys, os, re, subprocess
red = "private/redact.txt"; have = set(open(red).read().split()) if os.path.exists(red) else set()
for d in sys.argv[1:]:
    vk = open(f"{d}/.sg_vault/local/vault_key").read().strip()
    new = {vk, *vk.split(":")}
    info = subprocess.run(["sgit","vault","info"], cwd=d, capture_output=True, text=True).stdout
    for m in re.finditer(r"(Vault ID|Read key|Vault key|Web URL):\s+(\S+)", info):
        v = m.group(2); new.add(v); new.update(re.split(r"[:#/]", v.split("#")[-1]))
    for m in re.finditer(r"HEAD:\s+(\S+)", info): pass
    new = {x for x in new if len(x) >= 6 and not x.startswith("http")}
    have |= new
open(red, "w").write("\n".join(sorted(have)) + "\n"); os.chmod(red, 0o600)
print("redaction list now holds", len(have), "entries")
