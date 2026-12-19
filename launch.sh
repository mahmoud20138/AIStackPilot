#!/bin/sh
set -eu
cd "$(dirname "$0")"
if ! python3 -c 'import sys; sys.exit(sys.version_info < (3, 10))' 2>/dev/null; then
    echo 'AIStackPilot requires Python 3.10 or newer on PATH as python3.' >&2
    exit 2
fi
exec python3 scripts/aiwa.py web
