#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
test "$(uname -s)" = Darwin
python3 ios/build.py
plutil -lint NawDownloader.shortcut
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
/usr/bin/shortcuts sign --mode anyone --input NawDownloader.shortcut --output "$tmp/NawDownloader-signed.shortcut"
signed="$tmp/NawDownloader-signed.shortcut"
test -s "$signed"
test "$(head -c4 "$signed")" = AEA1
mv "$signed" NawDownloader-signed.shortcut
shasum -a 256 NawDownloader-signed.shortcut
