#!/usr/bin/env bash
# Build the production output of the website.
#   usage: scripts/build-prod.sh <docs-dir> <out-dir> <version>
# A copy of the docs folder where every page is pre-rendered to static HTML (scripts/prerender.mjs)
# and the local css/js links are cache-busted. main (development) serves docs/ as it is and loads
# the data with JavaScript; pages-prod (production) serves this output.
set -euo pipefail
docs="$1"; out="$2"; version="$3"

rm -rf "$out"
mkdir -p "$out"
cp -r "$docs"/. "$out"/

# --- PRE-RENDER (SEO, issue #111) -------------------------------------------
# Render each page in headless Chromium and save the result, so production has the
# tables and chart text in the markup while main keeps loading the data at runtime.
# Fails the build if a page still shows "Loading", has a script error or a data 404.
# Needs `npm install --no-save playwright` and its Chromium (see README). Set
# PRERENDER=0 to skip it (a plain copy of docs/, as before).
if [ "${PRERENDER:-1}" != "0" ]; then
  node "$(dirname "$0")/prerender.mjs" "$out" ${PRERENDER_VERIFY:+--verify}
fi
# -----------------------------------------------------------------------------

# Cache-bust: stamp every page's local css/js links with this build's version,
# so browsers never mix a new page with an old stylesheet or script.
find "$out" -name '*.html' -print0 | xargs -0 perl -pi -e \
  "s{(assets/[A-Za-z0-9_.-]+\\.(?:css|js))(?:\\?v=[^\"]*)?\"}{\$1?v=${version}\"}g"

# Tell GitHub Pages to serve the files as they are (no Jekyll).
touch "$out/.nojekyll"
