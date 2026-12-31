#!/usr/bin/env bash
# scripts/build-local.sh
# Build the whole site on your own computer, for testing. Nothing is pushed or published.
#
#     scripts/build-local.sh                 # what the live site would show today
#     scripts/build-local.sh --all           # also drafts and future-dated articles
#     scripts/build-local.sh --serve         # build, then open it at http://localhost:1320/
#     scripts/build-local.sh --all --serve   # both
#
# It runs the same two build steps as .github/workflows/hugo.yml (hugo --minify, then pagefind),
# so search works here, which it doesn't in `hugo server`. Search needs a working Node (npx);
# without one the pages still build, but search won't work. The differences from the live build:
#   - links point to localhost, and Google Analytics and Clarity are left out
#   - it uses the calendar, comet, ISS and star map files already on this computer.
#     Run scripts/local-data.sh first to refresh the data files.
#
# The site goes in _TEMP_/local-build, which git ignores. Each run replaces the last one.
# While you are writing, `hugo server -D -F` is quicker.

set -euo pipefail
cd "$(dirname "$0")/.."

OUT="_TEMP_/local-build"
PORT="${PORT:-1320}"
FLAGS=()
SERVE=no
for arg in "$@"; do
  case "$arg" in
    --all)   FLAGS+=(--buildDrafts --buildFuture) ;;
    --serve) SERVE=yes ;;
    *) echo "Unknown option: $arg. Use --all, --serve, or both." >&2; exit 2 ;;
  esac
done

want="$(sed -n "s/.*hugo-version: *'\([0-9.]*\)'.*/\1/p" .github/workflows/hugo.yml)"
have="$(hugo version)"
case "$have" in
  *"v$want"[-+\ ]*) ;;
  *) echo "Note: the live site is built with Hugo $want. This computer has: $have" ;;
esac

# ${FLAGS[@]+...} keeps the bash 3.2 that comes with macOS from stopping on an empty list.
hugo --minify --environment development --baseURL "http://localhost:$PORT/" \
  --cleanDestinationDir --destination "$OUT" ${FLAGS[@]+"${FLAGS[@]}"}
if ! npx --yes pagefind --site "$OUT"; then
  echo "WARNING: the search step failed, so site search won't work in this build. The pages are fine." >&2
  echo "         Check that Node works: node --version" >&2
fi

echo "Built in $OUT"
if [ "$SERVE" = yes ]; then
  echo "Open http://localhost:$PORT/ (press Ctrl+C to stop)"
  exec python3 -m http.server "$PORT" --bind 127.0.0.1 --directory "$OUT"
fi
echo "To look at it: scripts/build-local.sh --serve"
