#!/usr/bin/env bash
# Run every test file, up to 4 files at a time. Exits 1 if any file fails.
cd "$(dirname "$0")" || exit 2
out=$(mktemp -d); trap 'rm -rf "$out"' EXIT
slow='sound|probe|render|qc|pack|subs|same_pictures'   # started first, so the run is not left waiting on one slow file
{ ls tests/test_*.py | grep -E "$slow"; ls tests/test_*.py | grep -vE "$slow"; } | xargs -P 4 -I{} bash -c \
  'f=$(basename {} .py); python3 -m pytest {} -q -p no:cacheprovider >"'"$out"'/$f.log" 2>&1 || echo {} >>"'"$out"'/failed"'
for l in "$out"/*.log; do printf '%-16s %s\n' "$(basename "$l" .log)" "$(tail -1 "$l")"; done
if [ -s "$out/failed" ]; then
  while read -r f; do echo "---- $f"; tail -40 "$out/$(basename "$f" .py).log"; done <"$out/failed"
  echo "FAIL"; exit 1
fi
awk '/ passed/{for(i=1;i<=NF;i++) if($(i+1)~/^passed/) n+=$i} END{print n " passed, all files"}' "$out"/*.log
