# Scrub the access token and every vault secret from a stream.
# Secrets: the token (by environment name), every entry in ./private/redact.txt (written by collect.py),
# and, as a backstop, anything shaped like an sgit read key, vault id line, or key in a URL fragment.
import os, sys, re
t = os.environ.get("SG_SEND_ACCESS_TOKEN", "")
lst = os.path.join(os.getcwd(), "private", "redact.txt")
secrets = sorted({l.strip() for l in open(lst) if l.strip()}, key=len, reverse=True) if os.path.exists(lst) else []
PAT = [(re.compile(r"sgit_private_read_[0-9a-f]+"), "[READ-KEY]"),
       (re.compile(r"(Vault ID|Passphrase|Vault key|Read key|Token):(\s+)(?!configured)(\S+)"), r"\1:\2[REDACTED]"),
       (re.compile(r"(https?://[^\s#]*)#\S+"), r"\1#[REDACTED]")]
for line in sys.stdin:
    if t: line = line.replace(t, "[SG_SEND_ACCESS_TOKEN]")
    for s in secrets: line = line.replace(s, "[REDACTED]")
    for p, r in PAT: line = p.sub(r, line)
    sys.stdout.write(line)
