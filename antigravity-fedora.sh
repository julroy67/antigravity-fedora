#!/usr/bin/sh
# Launcher for Antigravity installed from RPM.
# Extra Electron flags can go in ~/.config/antigravity-fedora-flags.conf (one per line).

FLAGS_FILE="${XDG_CONFIG_HOME:-$HOME/.config}/antigravity-fedora-flags.conf"
if [ -r "$FLAGS_FILE" ]; then
    set -- $(grep -v '^[[:space:]]*#' "$FLAGS_FILE") "$@"
fi

exec /opt/antigravity-fedora/antigravity "$@"
