#!/bin/sh
# Copy the Kombuchelada kit (stylesheet, font, license) into a project's site.
# Usage: scripts/sync-kit.sh <destination-dir>
#   e.g. from a project repo: ~/Projects/kombuchelada.github.io/scripts/sync-kit.sh site/kit
# The copy is stamped with the hub commit it came from. Never edit a copy: change kit/ here,
# then re-run this in each project.
set -eu
dest=${1:?usage: sync-kit.sh <destination-dir>}
here=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$dest/fonts"
cp "$here/kit/kombuchelada.css" "$dest/kombuchelada.css"
cp "$here/kit/fonts/archivo-latin.woff2" "$here/kit/fonts/OFL.txt" "$dest/fonts/"
rev=$(git -C "$here" rev-parse --short HEAD 2>/dev/null || echo unknown)
printf 'Copied from https://github.com/Kombuchelada/kombuchelada.github.io/tree/main/kit at %s.\nDo not edit: change the kit there and re-run scripts/sync-kit.sh.\n' "$rev" > "$dest/SOURCE.txt"
echo "kit $rev -> $dest"
