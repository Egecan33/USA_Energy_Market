#!/usr/bin/env bash
# Publish committed main to the public copy without third-party full text.
#
# The public repo (Egecan33/USA_Energy_Market) carries the code, registries, docs, vault notes,
# lessons and dashboard. It never carries podcast transcripts or full paper text, in any commit:
# git-filter-repo removes them from the whole history of a fresh clone before every push. The
# filter is deterministic, so unchanged commits keep their hashes and a normal push fast-forwards.
#
# Usage: scripts/publish-public.sh [--force]    (make public)
#   --force  overwrite the public main when its history diverged (for example after the filter
#            itself changed). Without it a diverged push is refused.
set -euo pipefail

PUBLIC_URL="${PUBLIC_URL:-https://github.com/Egecan33/USA_Energy_Market.git}"
BRANCH="${BRANCH:-main}"
FORCE=""
[[ "${1:-}" == "--force" ]] && FORCE="--force"

repo="$(git rev-parse --show-toplevel)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

echo "clone: $BRANCH from $repo (committed work only)"
git clone -q --no-local --single-branch -b "$BRANCH" "$repo" "$work/public"
cd "$work/public"

echo "filter: drop transcripts, paper text and vault transcript notes from every commit"
uv tool run --from git-filter-repo git-filter-repo --force --quiet --invert-paths \
  --path data/transcripts/ \
  --path data/text/ \
  --path-glob 'vault/*(Transcript).md'

left="$(git log --format= --name-only | sort -u \
  | grep -cE '^"?(data/(transcripts|text)/|vault/.*\(Transcript\)\.md"?$)' || true)"
if [[ "$left" != "0" ]]; then
  echo "abort: $left stripped paths still present" >&2
  exit 1
fi

echo "scan: credential patterns across the filtered history"
hits="$(git log -p | grep -oE '(gh[pousr]_[A-Za-z0-9]{30,}|sk-(ant-)?[A-Za-z0-9_]{30,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|xox[bpa]-[A-Za-z0-9-]{20,}|AIza[0-9A-Za-z_-]{35})' | sort -u || true)"
if [[ -n "$hits" ]]; then
  echo "abort: possible credentials in history:" >&2
  echo "$hits" | cut -c1-12 | sed 's/$/…/' >&2
  exit 1
fi

echo "push: ${PUBLIC_URL##*@} $BRANCH"
git push $FORCE "$PUBLIC_URL" "HEAD:refs/heads/$BRANCH"
echo "public: $(git rev-parse --short HEAD) $(git log -1 --format=%s)"
