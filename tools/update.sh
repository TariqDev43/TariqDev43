#!/bin/bash
# Daily: refresh the profile stats SVGs and push if they changed.
set -e
cd "$(dirname "$0")/.."
git pull -q --rebase
python3 -I tools/stats.py assets >/dev/null
git add assets/*.svg
git diff --cached --quiet || { git commit -qm "Stats: daily update"; git push -q; }
