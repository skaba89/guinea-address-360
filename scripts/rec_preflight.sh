#!/usr/bin/env bash
set -euo pipefail
: "${GA360_DB_PASSWORD:?missing password}"
: "${GA360_DATABASE_URL:?missing database URL}"
: "${GA360_DEMO_TOKEN:?missing token}"
[[ ${#GA360_DB_PASSWORD} -ge 20 && ${#GA360_DEMO_TOKEN} -ge 32 ]]
docker compose version >/dev/null
docker compose -f compose.mvp.yml config --quiet
echo "REC configuration valid; deployment not executed"
