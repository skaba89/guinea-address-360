#!/usr/bin/env bash
set -euo pipefail
umask 077
out=${1:?backup destination required}
[[ ! -e "$out" ]] || { echo "Destination exists" >&2; exit 1; }
tmp=$(mktemp "${out}.XXXXXX")
trap 'rm -f "$tmp"' EXIT
docker compose -f compose.mvp.yml exec -T db pg_dump -U ga360 -d ga360 -Fc > "$tmp"
test -s "$tmp"
mv -n "$tmp" "$out"
sha256sum "$out" > "$out.sha256"
