#!/bin/sh
# usage: build_pair.sh style kind   (run in an empty work folder; every path is quoted, so folders with spaces work)
REPO=${REPO:?set REPO to the agent-skills folder}
s=$1; k=$2; W=$(pwd)
# wordcraft-cli: WORDCRAFT_CLI, else ~/AppImages/wordcraft-cli (the AppImage CLI), else wordcraft-cli on PATH (the Flatpak link)
wc=${WORDCRAFT_CLI:-}
if [ -z "$wc" ]; then
  if [ -x "$HOME/AppImages/wordcraft-cli" ]; then wc=$HOME/AppImages/wordcraft-cli
  else wc=$(command -v wordcraft-cli) || { echo "build_pair.sh: wordcraft-cli not found: set WORDCRAFT_CLI, keep ~/AppImages/wordcraft-cli, or put the wordcraft-cli link (tools/craft-cli) on PATH" >&2; exit 1; }
  fi
fi
PYTHONDONTWRITEBYTECODE=1 python3 -I "$REPO/styles/build_wordcraft.py" "$s" "$k" "$W/wc-$s-$k.docx" --paper=a4 --overwrite > "$W/wc-$s-$k.json" 2>/dev/null && "$wc" run --script "$W/wc-$s-$k.json" >/dev/null 2>&1
PYTHONDONTWRITEBYTECODE=1 python3 "$REPO/genoffice-supplement/build_genoffice.py" "$s" "$k" "$W/go-$s-$k.docx" --paper=a4 >/dev/null 2>"$W/err-$s-$k.txt"
for p in wc go; do rm -rf "r-$p-$s-$k"; genoffice render "$W/$p-$s-$k.docx" --out "$W/r-$p-$s-$k" --json >/dev/null 2>&1; done
