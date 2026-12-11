#!/usr/bin/env bash
set -euo pipefail
archive=${1:?archive required}
remote=${GA360_BACKUP_REMOTE:?configured rclone remote required}
[[ "$remote" == *:* && "$remote" != -* ]]
test -s "$archive"
sha256sum -c "$archive.sha256"
rclone copyto --immutable "$archive" "$remote/$(basename "$archive")"
rclone copyto --immutable "$archive.sha256" "$remote/$(basename "$archive").sha256"
