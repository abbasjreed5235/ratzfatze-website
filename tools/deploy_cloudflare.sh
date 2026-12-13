#!/bin/sh
# Lädt die Website zu Cloudflare (Worker "ratzfatze", Domain ratzfatze.de).
# Veröffentlicht wird NUR der Ordner dist/, der hier jedes Mal frisch gebaut wird.
#   ./tools/deploy_cloudflare.sh          -> mit Google-Sperre (solange Impressum unvollständig)
#   ./tools/deploy_cloudflare.sh live     -> für Google freigegeben
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd)
DIST="$ROOT/dist"
rm -rf "$DIST"
mkdir "$DIST"
cp "$ROOT"/index.html "$ROOT"/impressum.html "$ROOT"/datenschutz.html "$ROOT"/sitemap.xml "$ROOT"/llms.txt "$DIST"/
cp -R "$ROOT"/assets "$ROOT"/entruempelung "$DIST"/
if [ "$1" = "live" ]; then
  cp "$ROOT"/robots.txt "$DIST"/
  cp "$ROOT"/_headers "$DIST"/_headers
else
  cp "$ROOT"/tools/preview/robots.txt "$DIST"/
  awk '{print} /^\/\*$/ && !d {print "  X-Robots-Tag: noindex, nofollow"; d=1}' "$ROOT"/_headers > "$DIST"/_headers
fi
echo "Dateien: $(find "$DIST" -type f | wc -l | tr -d ' ')"
cd "$ROOT" && npx -y wrangler@4 deploy
