#!/bin/sh
# One offline verification job per preselected snapshot. No image pull or account access.
set -eu
test "$#" = 3 || { echo 'usage: sh batch.sh IMAGE@sha256:DIGEST SNAPSHOT RECEIPT_SHA256' >&2; exit 2; }
printf '%s\n' "$1" | grep -Eq '^[a-z0-9][a-z0-9./:_-]*@sha256:[0-9a-f]{64}$' || exit 2
tool=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
input=$(CDPATH= cd -- "$2" && pwd -P)
case "$tool$input" in *,*) exit 2 ;; esac
exec docker run --rm --pull never --network none --read-only --cap-drop ALL \
  --security-opt no-new-privileges --user "$(id -u):$(id -g)" \
  --memory 512m --cpus 1 --pids-limit 40 \
  --mount "type=bind,source=$tool/ledger.py,target=/ledger.py,readonly" \
  --mount "type=bind,source=$input,target=/snapshot,readonly" \
  --entrypoint python3 "$1" -I -B /ledger.py verify /snapshot "$3"
