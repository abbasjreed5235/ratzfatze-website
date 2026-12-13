#!/bin/sh
# Lädt die komplette Seite auf die Vorschau (klarraum.liaviva.de) hoch.
# Baut jedes Mal einen frischen Ordner aus dem Projekt; die Vorschau bleibt für Google gesperrt.
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd)
OUT=$(mktemp -d)
trap 'rm -r "$OUT"' EXIT
cp "$ROOT"/index.html "$ROOT"/impressum.html "$ROOT"/datenschutz.html "$ROOT"/sitemap.xml "$ROOT"/llms.txt "$ROOT"/_headers "$OUT"/
cp -R "$ROOT"/assets "$ROOT"/entruempelung "$OUT"/
cp "$ROOT"/tools/preview/robots.txt "$ROOT"/tools/preview/netlify.toml "$OUT"/
# Vorschau: zusätzlich Google-Sperre in die Header schreiben (nur im Upload-Ordner, nicht im Projekt)
awk '{print} /^\/\*$/ && !d {print "  X-Robots-Tag: noindex, nofollow"; d=1}' "$ROOT"/_headers > "$OUT"/_headers
echo "Dateien: $(find "$OUT" -type f | wc -l | tr -d ' ')"
npx -y netlify-cli@17.38.1 deploy --dir "$OUT" --prod --site 0eb93f51-2320-45a8-84f7-1eee63f5e8c9 --message "${1:-Vorschau-Update}"
