# RatzFatz Entrümpelung – Website

Live: https://ratzfatze.de (Hetzner Webhosting, statische Dateien; DNS bei Cloudflare)

## Aufbau
- `index.html` – Startseite, `impressum.html`, `datenschutz.html`
- `entruempelung/<stadt>/` – Stadtseiten (erzeugt mit `tools/build_cities.py`)
- `assets/` – Bilder (WebP), Schriften, JS (GSAP, Lenis, main.js), CSS
- `_headers` – Sicherheits- und Cache-Header

## Veröffentlichen
```bash
./tools/deploy_hetzner.sh
```
Es wird nur der frisch gebaute Ordner `dist/` hochgeladen.
