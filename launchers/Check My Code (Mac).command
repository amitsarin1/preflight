#!/bin/bash
# preflight one-click launcher (Mac).
# First run: right-click -> Open (Gatekeeper). It installs preflight for the
# current user if needed, asks for your project folder, scans it, and opens
# the report.
set -e
clear
echo "preflight — is your project ready to ship?"
echo

if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 is required. Install it from https://www.python.org/downloads/"
  echo "then double-click this file again."
  read -r -p "Press Enter to close."
  exit 1
fi

if ! python3 -m preflight --version >/dev/null 2>&1; then
  echo "First run — installing preflight for your user (one time)..."
  # prefer the local repo copy if this launcher lives inside it
  HERE="$(cd "$(dirname "$0")/.." && pwd)"
  if [ -f "$HERE/pyproject.toml" ]; then
    python3 -m pip install --user --quiet "$HERE"
  else
    python3 -m pip install --user --quiet preflight
  fi
fi

echo "Drag your project folder into this window, then press Enter:"
read -r RAW
FOLDER="$(echo "$RAW" | sed "s/^'//; s/'$//" | xargs)"
if [ ! -d "$FOLDER" ]; then
  echo "That doesn't look like a folder: $FOLDER"
  read -r -p "Press Enter to close."
  exit 1
fi

echo
python3 -m preflight "$FOLDER"
REPORT="$FOLDER/preflight_report.md"
if [ -f "$REPORT" ]; then
  open "$REPORT" 2>/dev/null || true
  echo "Report opened: $REPORT"
fi
echo
read -r -p "Done. Press Enter to close."
