#!/bin/sh
# Screenshot a page with headless Chromium, as a visitor sees it.
# Usage: scripts/shoot.sh <url-or-file> <out.png> [width=1280] [light|dark] [height=2400]
# A local path is opened as file://. Dark uses the page's prefers-color-scheme: dark styles.
set -eu
src=$1; out=$2; w=${3:-1280}; scheme=${4:-light}; h=${5:-2400}
case "$src" in http*|file:*) url=$src ;; *) url="file://$(realpath "$src")" ;; esac
[ "$scheme" = dark ] && pref=0 || pref=1
chromium --headless=new --no-sandbox --hide-scrollbars --disable-gpu --force-device-scale-factor=1 \
  --blink-settings=preferredColorScheme=$pref --virtual-time-budget=6000 \
  --window-size="$w,$h" --screenshot="$out" "$url" >/dev/null 2>&1
echo "$out"
