"""Hängt an alle Bild-, Schrift-, CSS- und Skript-Adressen eine Versionsnummer (?v=N),
damit Browser und Handys garantiert die neue Datei laden.

Aufruf:  python3 tools/version_assets.py 2      (Zahl bei jeder Asset-Änderung erhöhen)
"""
import re, sys, os
V = sys.argv[1] if len(sys.argv) > 1 else "2"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["index.html", "impressum.html", "datenschutz.html", "assets/city.css", "assets/legal.css", "tools/build_cities.py"]
pat = re.compile(r'((?:/|\b)assets/[A-Za-z0-9_./-]+\.(?:webp|png|jpg|woff2|css|js)|(?<=url\()(?:fonts|/assets/fonts)/[A-Za-z0-9_.-]+\.woff2)(\?v=[0-9]+)?')

for f in FILES:
    p = os.path.join(ROOT, f)
    s = open(p, encoding="utf-8").read()
    n = pat.sub(lambda m: m.group(1) + "?v=" + V, s)
    # main.js hatte eine Datumsversion -> vereinheitlichen
    n = re.sub(r"main\.js\?v=[0-9]+\?v=[0-9]+", "main.js?v=" + V, n)
    open(p, "w", encoding="utf-8").write(n)
    print(f, len(pat.findall(s)), "Adressen")
