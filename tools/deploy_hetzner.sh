#!/bin/sh
# Lädt die Website per SFTP zu Hetzner Webhosting (ratzfatze.de, public_html).
# Veröffentlicht wird NUR der Ordner dist/, der hier jedes Mal frisch gebaut wird.
#   ./tools/deploy_hetzner.sh
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd)
DIST="$ROOT/dist"
# Zugang steht nur lokal (nicht im Repo): HETZNER_SFTP=benutzer@server
. "$ROOT/tools/hetzner/zugang.env"
rm -rf "$DIST"; mkdir "$DIST"
cp "$ROOT"/index.html "$ROOT"/impressum.html "$ROOT"/datenschutz.html "$ROOT"/sitemap.xml "$ROOT"/llms.txt "$ROOT"/robots.txt "$DIST"/
cp -R "$ROOT"/assets "$ROOT"/entruempelung "$DIST"/
cp "$ROOT"/tools/hetzner/htaccess "$DIST"/.htaccess
find "$DIST" -name .DS_Store -delete
find "$DIST" -type d -exec chmod 755 {} +
find "$DIST" -type f -exec chmod 644 {} +
echo "Dateien: $(find "$DIST" -type f | wc -l | tr -d ' ')"
cd "$DIST"
{ find . -mindepth 1 -type d | sed 's|^\./||' | sort | while read -r d; do echo "-mkdir \"public_html/$d\""; done
  find . -type f | sed 's|^\./||' | sort | while read -r f; do echo "put -p \"$f\" \"public_html/$f\""; done
} | sftp -q -b - -i "$HOME/.ssh/ratzfatze_deploy" -o IdentitiesOnly=yes -o LogLevel=ERROR \
    -o UserKnownHostsFile="$ROOT/tools/hetzner/known_hosts" "$HETZNER_SFTP" > /dev/null
echo "Fertig: hochgeladen zu Hetzner."
