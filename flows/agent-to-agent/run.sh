#!/usr/bin/env bash
# F-0015 flow: an agent-to-agent hand-off through one SG/Send vault, with sgit (sgit-ai 0.27.0).
# Run from a work folder (not a repository) that holds seed/ (test material) and private/ (mode 700).
# The access token is read from the environment by name only. The vault key never leaves private/;
# every line of output goes through scrub.py, which replaces the token and every vault secret.
set -uo pipefail
T="$(dirname "$0")/../tools"; S() { python3 "$T/scrub.py"; }
say() { printf '\n## %s  (%s)\n' "$1" "$(date -u +%H:%M:%SZ)"; }
: "${SG_SEND_ACCESS_TOKEN:?the environment must provide SG_SEND_ACCESS_TOKEN}"
TOK=(--token "$SG_SEND_ACCESS_TOKEN")

say "Agent A creates a vault"
sgit "${TOK[@]}" create agent-a 2>&1 | S
python3 "$T/collect.py" agent-a >/dev/null
cp agent-a/.sg_vault/local/vault_key private/vault_key.agent-a   # stays private

say "Agent A writes a brief and three test files, commits and pushes"
cp seed/* agent-a/
(cd agent-a && sgit commit "brief for agent B (test material)" && sgit "${TOK[@]}" push) 2>&1 | S

say "Agent B clones the vault with the key it was handed (read from a file on stdin, not argv)"
sgit "${TOK[@]}" clone - agent-b < private/vault_key.agent-a 2>&1 | S
(cd agent-b && ls -1 && echo '--- brief.md:' && cat brief.md) 2>&1 | S

say "Agent B does the work and pushes its report"
(cd agent-b && {
  echo "# Report from agent B (test material)"; echo
  echo "| file | words |"; echo "|---|---|"
  for f in brief.md note.txt; do echo "| $f | $(wc -w < $f) |"; done
  echo; echo "test-image.png: $(python3 -c "from PIL import Image;print('%dx%d'%Image.open('test-image.png').size)") pixels"
} > report.md && sgit commit "report from agent B" && sgit "${TOK[@]}" push) 2>&1 | S

say "Agent A pulls and reads the report"
(cd agent-a && sgit "${TOK[@]}" pull && cat report.md) 2>&1 | S

say "The history, as agent A sees it"
(cd agent-a && sgit history log) 2>&1 | S
