#!/usr/bin/env bash
# Builds this delivery's page with the F-0024 template (tools/template/), without editing the delivery's own files:
# the record (request.json, status.json, models.json, flow.md, ...) is copied to a scratch folder, page.json (the page
# text, F-0024 d6: cl-4.workshop.copywriter's fields, consent limits kept) is laid over delivery.json there, and the
# page is built into _site/ and checked. Media and prompts in full appear only once the delivery is signed off.
#   bash tools/build-site.sh            -> _site/
set -euo pipefail
cd "$(dirname "$0")/.."
B=$(mktemp -d); trap 'rm -rf "$B"' EXIT
tar --exclude=./.git --exclude=./_site --exclude=./tools --exclude=./site -cf - . | tar -xf - -C "$B"
node -e '
const fs=require("fs"),p=process.argv[1];
const base=fs.existsSync(p+"/delivery.json")?JSON.parse(fs.readFileSync(p+"/delivery.json","utf8")):{};
const page=JSON.parse(fs.readFileSync("page.json","utf8"));
fs.writeFileSync(p+"/delivery.json",JSON.stringify({...base,...page},null,1));' "$B"
# page-team.json (optional): the team.json the template reads, for a delivery whose record has none yet.
[ -f page-team.json ] && [ ! -f "$B/team.json" ] && cp page-team.json "$B/team.json"
# page-redact.json (optional): [{"file": "checks.md", "match": "regex", "note": "..."}]: in the scratch copy only, each
# line of that file matching the regex becomes the note, or is dropped when the note is "" (left out of the public page).
if [ -f page-redact.json ]; then node -e '
const fs=require("fs"),p=process.argv[1];
for (const r of JSON.parse(fs.readFileSync("page-redact.json","utf8"))) {
  const f=p+"/"+r.file; if (!fs.existsSync(f)) continue; const re=new RegExp(r.match,"i");
  fs.writeFileSync(f, fs.readFileSync(f,"utf8").split("\n").filter(l=>!(re.test(l)&&r.note==="")).map(l=>re.test(l)?(l.match(/^(\s*(?:[-*]|\d+\.)\s+)/)||["",""])[1]+(r.note||"(withheld until Dinis has heard it)"):l).join("\n"));
}' "$B"; fi
rm -rf _site
node tools/template/build.mjs "$B" --out "$PWD/_site"
node tools/template/check.mjs "$PWD/_site" "$B"
