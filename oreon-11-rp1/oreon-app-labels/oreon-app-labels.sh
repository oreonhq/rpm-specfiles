#!/bin/sh
OVERLAY="${XDG_CACHE_HOME:-$HOME/.cache}/oreon-app-labels"
if [ -n "${HOME:-}" ]; then
mkdir -p "$OVERLAY/applications" 2>/dev/null || :
oreon_rest="${XDG_DATA_DIRS:-/usr/local/share:/usr/share}"
oreon_dirs="$OVERLAY"
while [ -n "$oreon_rest" ]; do
    case "$oreon_rest" in
        *:*)
            oreon_dir=${oreon_rest%%:*}
            oreon_rest=${oreon_rest#*:}
            ;;
        *)
            oreon_dir=$oreon_rest
            oreon_rest=
            ;;
    esac
    case "$oreon_dir" in
        ""|"$OVERLAY"|"$OVERLAY"/) ;;
        *) oreon_dirs="$oreon_dirs:$oreon_dir" ;;
    esac
done
XDG_DATA_DIRS=$oreon_dirs
export XDG_DATA_DIRS
fi
unset OVERLAY oreon_rest oreon_dirs oreon_dir
