#!/bin/zsh
set -eu
cd "${0:A:h}"
export CLAIMCHECK_FLOW_URL="${CLAIMCHECK_FLOW_URL:-http://127.0.0.1:7860/api/v1/run/3512ddce-182d-47dd-a474-1a2fe0b8370d}"
exec /usr/bin/python3 -B server.py
