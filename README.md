# RatzFatz Entrümpelung – Website

Live: https://ratzfatze.de (Cloudflare Workers, statische Dateien)

## Aufbau
- `index.html` – Startseite, `impressum.html`, `datenschutz.html`
- `entruempelung/<stadt>/` – Stadtseiten (erzeugt mit `tools/build_cities.py`)
- `assets/` – Bilder (WebP), Schriften, JS (GSAP, Lenis, main.js), CSS
- `_headers` – Sicherheits- und Cache-Header

## Veröffentlichen
```bash
./tools/deploy_cloudflare.sh        # mit Google-Sperre (noindex)
./tools/deploy_cloudflare.sh live   # für Google freigegeben
```
Es wird nur der frisch gebaute Ordner `dist/` hochgeladen.
