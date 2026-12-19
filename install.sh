#!/usr/bin/env bash
# Build and install the package, then set up Live.
# Usage: ./install.sh [ableton_live_....zip]
set -euo pipefail
zip="${1:+$(realpath -- "$1")}"
cd "$(dirname "$(realpath "$0")")"

[ "$(id -u)" -ne 0 ] || { echo "Run this as your own user, not root." >&2; exit 1; }
command -v makepkg >/dev/null || { echo "This needs Omarchy or another Arch-based system." >&2; exit 1; }
[ -e /dev/ntsync ] || echo "Note: /dev/ntsync is missing. Live runs better on Linux 6.14 or newer."

omarchy pkg add base-devel 2>/dev/null || sudo pacman -S --needed base-devel
makepkg --syncdeps --install --needed --clean
sessioncellar-setup ${zip:+"$zip"}
