#!/bin/bash
# bash kit/publish.sh stories/002-caraboo  -> puts Part_*.mp4 + Thumb_*.jpg on the throw-away "media" branch and prints public links
set -e
S=$(cd "$1" && pwd); R=$(git -C "$S" rev-parse --show-toplevel); N=$(basename "$S"); U=$(git -C "$R" remote get-url origin); D=$(mktemp -d)
cp "$S"/Part_*.mp4 "$S"/Thumb_*.jpg "$D"/; cd "$D"; mkdir "$N"; mv Part_* Thumb_* "$N"/
git init -q -b media; git add .; git -c user.name="Paper Crown Crooks" -c user.email="noreply@users.noreply.github.com" commit -qm "Media $N"
# media holds only the newest story, so the repository stays small
git push -q --force "$U" media
C=$(git rev-parse HEAD); P=$(echo "$U" | sed -E 's#.*github.com[/:]##; s#\.git$##; s#^.*/([^/]+/[^/]+)$#\1#')
for f in "$N"/*; do echo "https://raw.githubusercontent.com/$P/$C/$f"; done
rm -rf "$D"
