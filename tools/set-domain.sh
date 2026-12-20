#!/bin/sh
# Usage: tools/set-domain.sh https://your-site.vercel.app
# Replaces the placeholder domain in canonicals, hreflang, Open Graph, JSON-LD, sitemap, robots and llms.txt.
set -e
[ -n "$1" ] || { echo "usage: $0 https://your-domain"; exit 1; }
NEW=$(printf %s "$1" | sed 's:/*$::')
cd "$(dirname "$0")/.."
find . -type f \( -name '*.html' -o -name '*.xml' -o -name '*.txt' \) -not -path './tools/*' \
  -exec perl -pi -e "s|https://YOUR-DOMAIN\.vercel\.app|$NEW|g" {} +
echo "Domain set to $NEW"
