#!/usr/bin/env bash
# Build the production output of the website.
#   usage: scripts/build-prod.sh <docs-dir> <out-dir> <version>
# Today this is a copy of the docs folder with cache-busting, so main (development)
# and pages-prod (production) serve the same pages. The pre-render step below is the
# place where each page will later be turned into static HTML for production (SEO).
set -euo pipefail
docs="$1"; out="$2"; version="$3"

rm -rf "$out"
mkdir -p "$out"
cp -r "$docs"/. "$out"/

# --- PRE-RENDER (future, see SEO issue #111) ---------------------------------
# Render each page to static HTML here, so production has the content in the
# markup while main keeps loading it at runtime. Nothing to do yet.
# -----------------------------------------------------------------------------

# Cache-bust: stamp every page's local css/js links with this build's version,
# so browsers never mix a new page with an old stylesheet or script.
find "$out" -name '*.html' -print0 | xargs -0 perl -pi -e \
  "s{(assets/[A-Za-z0-9_.-]+\\.(?:css|js))(?:\\?v=[^\"]*)?\"}{\$1?v=${version}\"}g"

# Tell GitHub Pages to serve the files as they are (no Jekyll).
touch "$out/.nojekyll"
