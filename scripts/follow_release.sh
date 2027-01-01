#!/usr/bin/env bash
# Keep _data/release.json on Uptelier's latest full release, and commit it when that
# changed. Drafts and pre-releases don't count: GitHub's "latest" leaves them out.
# Says changed=true in $GITHUB_OUTPUT when the site has to be built again.
set -euo pipefail
file=_data/release.json
idle_days=45 # GitHub switches off schedules in a public repo after 60 days without activity
tmp=$(mktemp -d)

if gh api repos/gchen19/uptelier/releases/latest > "$tmp/release" 2> "$tmp/error"; then
  new=$(jq -c '{version: .tag_name, url: .html_url}' "$tmp/release")
  jq -e '(.version | test("^v[0-9][0-9A-Za-z.+-]*$")) and (.url | startswith("https://github.com/gchen19/uptelier/releases/"))' <<< "$new" > /dev/null ||
    { echo "::warning::Not shown, unexpected name or address: $new"; exit 0; }
elif grep -q 'HTTP 404' "$tmp/error"; then
  new='{"version":null,"url":null}' # no release, so the page names none
else
  cat "$tmp/error"
  echo "::warning::GitHub didn't answer. The next run tries again."
  exit 0
fi

old=$(jq -c '{version, url}' "$file")
if [ "$new" != "$old" ]; then
  message="Latest release: $(jq -r '.version // "none"' <<< "$new")"
  echo "changed=true" >> "$GITHUB_OUTPUT"
elif [ $(( ($(date +%s) - $(git log -1 --format=%ct)) / 86400 )) -ge "$idle_days" ]; then
  message="Still on the latest release (keeps the release check switched on)"
else
  echo "No change: $(jq -r '.version // "no release"' <<< "$new")"
  exit 0
fi

jq --arg day "$(date -u +%F)" '. + {checked: $day}' <<< "$new" > "$file"
git add "$file"
git -c user.name='github-actions[bot]' -c user.email='41898282+github-actions[bot]@users.noreply.github.com' commit -qm "$message"
git push -q
echo "$message"
