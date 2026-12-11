#!/usr/bin/env bash
set -euo pipefail
umask 077
remote=${GA360_BACKUP_REMOTE:?configured remote required}
name=${1:?archive basename required}
dest=${2:?new local directory required}
[[ "$name" =~ ^[A-Za-z0-9._-]+$ && "$name" != "." && "$name" != ".." && "$name" != -* ]]
[[ "$remote" == *:* && "$remote" != -* ]]
mkdir -- "$dest"
rclone copyto "$remote/$name" "$dest/$name"
rclone copyto "$remote/$name.sha256" "$dest/$name.sha256"
expected=$(awk 'NR==1 {print $1}' "$dest/$name.sha256")
[[ "$expected" =~ ^[a-fA-F0-9]{64}$ ]]
actual=$(sha256sum "$dest/$name" | awk '{print $1}')
[[ "$actual" == "$expected" ]]
echo "Archive integrity verified; restore into isolated database only."
