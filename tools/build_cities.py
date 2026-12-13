"""Erzeugt die Einzugsgebiet-Seiten /entruempelung/<ort>/ sowie sitemap.xml.

Aufruf (im Projektordner):  python3 tools/build_cities.py
Vor dem Livegang BASE auf die echte Domain ändern und erneut ausführen.
"""
import json, os, html
from datetime import date

BASE = "https://ratzfatze.de"          # <- beim Livegang auf die echte Domain ändern
PHONE_DISPLAY, PHONE_TEL, WA = "01575 1185235", "+4915751185235", "4915751185235"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CITIES = [
    dict(slug="esslingen", name="Esslingen", full="Esslingen am Neckar", kreis="Landkreis Esslingen",
         parts=["Altstadt", "Oberesslingen", "Mettingen", "Berkheim", "Zell", "Pliensauvorstadt"],
         near=["ostfildern", "filderstadt", "fellbach"],
         local="In der historischen Altstadt mit ihren engen Gassen planen wir Zufahrt, Halteverbotszone und Tragewege schon bei der Besichtigung, damit am Räumungstag alles reibungslos läuft."),
    dict(slug="ludwigsburg", name="Ludwigsburg", full="Ludwigsburg", kreis="Landkreis Ludwigsburg",
         parts=["Innenstadt", "Eglosheim", "Oßweil", "Hoheneck", "Neckarweihingen", "Grünbühl"],
         near=["kornwestheim", "waiblingen", "leonberg"],
         local="Ob Altbauwohnung in der Innenstadt oder Einfamilienhaus in den Stadtteilen: Wir räumen auch über mehrere Etagen ohne Aufzug und schützen dabei Treppenhaus und Böden."),
    dict(slug="boeblingen", name="Böblingen", full="Böblingen", kreis="Landkreis Böblingen",
         parts=["Innenstadt", "Dagersheim", "Diezenhalde", "Rauher Kapf"],
         near=["sindelfingen", "leonberg", "leinfelden-echterdingen"],
         local="Für Unternehmen und Hausverwaltungen im Kreis Böblingen räumen wir auch Büros, Lager und Werkstätten, planbar zum Wunschtermin und mit Rechnung."),
    dict(slug="sindelfingen", name="Sindelfingen", full="Sindelfingen", kreis="Landkreis Böblingen",
         parts=["Innenstadt", "Maichingen", "Darmsheim", "Goldberg", "Eichholz"],
         near=["boeblingen", "leonberg", "leinfelden-echterdingen"],
         local="In größeren Wohnanlagen stimmen wir Aufzugnutzung, Zeiten und Stellplatz vorab mit der Hausverwaltung ab, damit Nachbarn möglichst wenig gestört werden."),
    dict(slug="fellbach", name="Fellbach", full="Fellbach", kreis="Rems-Murr-Kreis",
         parts=["Kernstadt", "Schmiden", "Oeffingen"],
         near=["waiblingen", "esslingen", "kornwestheim"],
         local="Fellbach grenzt direkt an Stuttgart-Bad Cannstatt. Entsprechend kurz sind unsere Wege, und Besichtigungstermine sind oft schon innerhalb weniger Tage möglich."),
    dict(slug="waiblingen", name="Waiblingen", full="Waiblingen", kreis="Rems-Murr-Kreis",
         parts=["Kernstadt", "Neustadt", "Hegnach", "Bittenfeld", "Beinstein", "Hohenacker"],
         near=["fellbach", "ludwigsburg", "esslingen"],
         local="Von der Altstadt an der Rems bis in die Ortschaften: Besichtigungstermine vereinbaren wir auch abends oder samstags, wenn es für Sie besser passt."),
    dict(slug="leonberg", name="Leonberg", full="Leonberg", kreis="Landkreis Böblingen",
         parts=["Kernstadt", "Eltingen", "Höfingen", "Gebersheim", "Warmbronn", "Ramtel"],
         near=["sindelfingen", "boeblingen", "ludwigsburg"],
         local="Viele Angehörige wohnen nicht selbst in Leonberg. Kein Problem: Schlüssel übergeben, wir räumen und schicken Ihnen Fotos vom besenreinen Ergebnis."),
    dict(slug="kornwestheim", name="Kornwestheim", full="Kornwestheim", kreis="Landkreis Ludwigsburg",
         parts=["Innenstadt", "Pattonville"],
         near=["ludwigsburg", "fellbach", "waiblingen"],
         local="Kornwestheim grenzt im Süden an Stuttgart-Zuffenhausen. Kurze Anfahrt bedeutet für Sie: schnelle Termine, auch bei knappen Kündigungsfristen."),
    dict(slug="filderstadt", name="Filderstadt", full="Filderstadt", kreis="Landkreis Esslingen",
         parts=["Bernhausen", "Bonlanden", "Plattenhardt", "Sielmingen", "Harthausen"],
         near=["leinfelden-echterdingen", "ostfildern", "esslingen"],
         local="Auf den Fildern räumen wir Häuser, Wohnungen, Garagen und Nebengebäude. Auch größere Mengen schaffen wir mit genug Team und Fahrzeugen oft an einem Tag."),
    dict(slug="ostfildern", name="Ostfildern", full="Ostfildern", kreis="Landkreis Esslingen",
         parts=["Nellingen", "Ruit", "Kemnat", "Scharnhausen", "Scharnhauser Park", "Parksiedlung"],
         near=["esslingen", "filderstadt", "leinfelden-echterdingen"],
         local="Ob Reihenhaus in Nellingen oder Wohnung im Scharnhauser Park: Wir übergeben die Räume besenrein und auf Wunsch direkt an Vermieter oder Käufer."),
    dict(slug="leinfelden-echterdingen", name="Leinfelden-Echterdingen", full="Leinfelden-Echterdingen", kreis="Landkreis Esslingen",
         parts=["Leinfelden", "Echterdingen", "Musberg", "Stetten", "Oberaichen", "Unteraichen"],
         near=["filderstadt", "ostfildern", "boeblingen"],
         local="Nahe Flughafen und Messe räumen wir neben Wohnungen und Häusern auch Gewerbeflächen, flexibel und in Absprache mit Ihren Betriebszeiten."),
]
BY = {c["slug"]: c for c in CITIES}

LEADS = [
    "Wir entrümpeln Wohnungen, Häuser, Keller und Büros in {full} und allen Stadtteilen. Kostenlose Besichtigung, schriftlicher Festpreis und besenreine Übergabe.",
    "Haushaltsauflösung, Wohnungsräumung oder voller Keller in {full}? Wir kommen kostenlos vorbei, nennen Ihnen einen verbindlichen Festpreis und übergeben die Räume besenrein.",
    "Ihr Team für Entrümpelung und Haushaltsauflösung in {full}: diskret, schnell und zum Festpreis, der vorher schriftlich feststeht.",
]

PHONE_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.8 19.8 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.12 4.18 2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/></svg>'

def e(t): return html.escape(t, quote=True)

def page(c, i):
    n, full, parts = c["name"], c["full"], c["parts"]
    url = f"{BASE}/entruempelung/{c['slug']}/"
    parts_txt = ", ".join(parts[:-1]) + " und " + parts[-1] if len(parts) > 1 else parts[0]
    faq = [
        (f"Was kostet eine Entrümpelung in {n}?",
         f"Der Preis hängt von Fläche, Füllgrad, Stockwerk und Zugänglichkeit ab. Nach der kostenlosen Besichtigung in {n} erhalten Sie einen schriftlichen Festpreis, an dem sich nichts mehr ändert. Verwertbare Gegenstände rechnen wir an."),
        (f"Fallen für {n} Anfahrtskosten an?",
         f"Nein. Die Anfahrt nach {full} ist im Festpreis enthalten. Die Besichtigung ist kostenlos und unverbindlich."),
        (f"Räumen Sie in allen Stadtteilen von {n}?",
         f"Ja, wir sind in ganz {full} im Einsatz, zum Beispiel in {parts_txt}."),
        ("Muss ich bei der Räumung dabei sein?",
         "Nein. Sie können uns den Schlüssel übergeben. Wir schicken Ihnen Fotos vom Ergebnis und übergeben auf Wunsch direkt an Vermieter oder Hausverwaltung."),
    ]
    services = [
        ("Haushaltsauflösung", f"Komplette Wohnung oder Haus in {n} nach Todesfall oder Umzug ins Pflegeheim, mit Wertanrechnung und Sicherung von Dokumenten und Fotos."),
        ("Wohnungsräumung", f"Besenrein und übergabefertig für Vermieter oder Käufer in {n}, auf Wunsch mit Küchenabbau und Bodenbelägen."),
        ("Keller, Dachboden & Garage", "Was sich über Jahre angesammelt hat, ist bei uns oft schon in einem halben Tag erledigt, inklusive Sperrmüll."),
        ("Büro & Gewerbe", f"Für Firmen und Hausverwaltungen in {n}: planbar, mit Rechnung und auf Wunsch datenschutzgerechter Aktenvernichtung."),
        ("Messie-Wohnung entrümpeln", "Diskret, ohne Urteil, mit neutralem Fahrzeug. Inklusive Grundreinigung und Desinfektion."),
        ("Fachgerechte Entsorgung", f"Wir trennen und bringen alles zu zugelassenen Entsorgungsstellen im {c['kreis']} und in der Region."),
    ]
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": url + "#service", "name": f"Entrümpelung {n}",
         "serviceType": "Entrümpelung und Haushaltsauflösung", "url": url,
         "provider": {"@id": BASE + "/#business"},
         "areaServed": {"@type": "City", "name": full, "containedInPlace": {"@type": "AdministrativeArea", "name": c["kreis"]}},
         "offers": {"@type": "Offer", "description": "Kostenlose Besichtigung, schriftlicher Festpreis"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Startseite", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Einzugsgebiet", "item": BASE + "/#einzugsgebiet"},
            {"@type": "ListItem", "position": 3, "name": f"Entrümpelung {n}", "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
    ]}
    near = "".join(f'<li><a href="/entruempelung/{s}/">Entrümpelung {e(BY[s]["name"])}</a></li>' for s in c["near"])
    near += '<li><a href="/">Entrümpelung Stuttgart</a></li>'
    title = f"Entrümpelung {n} – Festpreis & besenrein | RatzFatz"
    desc = f"Entrümpelung & Haushaltsauflösung in {full}: kostenlose Besichtigung, schriftlicher Festpreis, besenreine Übergabe. Jetzt anrufen: {PHONE_DISPLAY}."
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0A0B0A">
<meta name="geo.region" content="DE-BW">
<meta name="geo.placename" content="{e(full)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="RatzFatz Entrümpelung">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(f'Entrümpelung {n} – RatzFatz macht Ihre Räume klar')}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{BASE}/assets/og-image.jpg?v=2">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/assets/favicon.png?v=2">
<link rel="preload" href="/assets/fonts/syne-latin-800-normal.woff2?v=2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-tight-latin-400-normal.woff2?v=2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/city.css?v=2">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False, separators=(",", ":"))}</script>
</head>
<body>
<header class="c-nav"><div class="wrap">
  <a href="/" aria-label="RatzFatz Entrümpelung, zur Startseite"><img src="/assets/ratzfatz-logo-360.webp?v=2" alt="RatzFatz Entrümpelung Stuttgart" width="360" height="102"></a>
  <a class="btn btn-lime" href="tel:{PHONE_TEL}" aria-label="Anrufen: {PHONE_DISPLAY}">{PHONE_SVG}<span>{PHONE_DISPLAY}</span></a>
</div></header>
<main>
  <nav class="crumbs wrap" aria-label="Brotkrumen"><ol><li><a href="/">Startseite</a></li><li><a href="/#einzugsgebiet">Einzugsgebiet</a></li><li aria-current="page">{e(n)}</li></ol></nav>
  <section class="c-hero"><div class="wrap">
    <p class="kicker">Entrümpelung &amp; Haushaltsauflösung · {e(c['kreis'])}</p>
    <h1>Entrümpelung {e(n)} <em class="s">ratzfatz.</em></h1>
    <p class="lead">{e(LEADS[i % len(LEADS)].format(full=full))}</p>
    <div class="ctas"><a class="btn btn-lime" href="tel:{PHONE_TEL}">{PHONE_SVG}Jetzt anrufen</a><a class="btn btn-line" href="/#preise">Preis berechnen</a></div>
    <ul class="trust"><li>Kostenlose Besichtigung in {e(n)}</li><li>Schriftlicher Festpreis</li><li>Besenreine Übergabe</li><li>Anfahrt inklusive</li></ul>
  </div></section>

  <section class="sec"><div class="wrap">
    <h2>In ganz {e(n)} für Sie da.</h2>
    <p class="intro">{e(c['local'])}</p>
    <ul class="chips" aria-label="Stadtteile">{''.join(f'<li>{e(p)}</li>' for p in parts)}</ul>
  </div></section>

  <section class="sec"><div class="wrap">
    <h2>Unsere Leistungen in {e(n)}.</h2>
    <p class="intro">Räumung, Demontage, Entsorgung und Endreinigung aus einer Hand. Persönliches wie Dokumente, Fotos und Wertsachen legen wir für Sie beiseite.</p>
    <div class="grid">{''.join(f'<article class="tile"><h3>{e(t)}</h3><p>{e(d)}</p></article>' for t, d in services)}</div>
  </div></section>

  <section class="sec"><div class="wrap">
    <h2>So läuft Ihre Entrümpelung in {e(n)} ab.</h2>
    <ol class="steps">
      <li><h3>Anrufen</h3><p>Kurz erzählen, worum es geht. Wir vereinbaren einen Termin in {e(n)}.</p></li>
      <li><h3>Besichtigen</h3><p>Kostenlos vor Ort oder per Videoanruf, falls Sie nicht in der Nähe wohnen.</p></li>
      <li><h3>Festpreis</h3><p>Schriftliches Angebot inklusive Wertanrechnung. Sie entscheiden in Ruhe.</p></li>
      <li><h3>Übergabe</h3><p>Wir räumen, entsorgen und übergeben die Räume besenrein.</p></li>
    </ol>
  </div></section>

  <section class="sec"><div class="wrap">
    <div class="price">
      <div><h2>Was kostet eine Entrümpelung in {e(n)}?</h2><p>Für eine erste Orientierung nutzen Sie unseren Preis-Rechner. Den verbindlichen Festpreis nennen wir nach der kostenlosen Besichtigung, ohne versteckte Zuschläge.</p></div>
      <a class="btn btn-lime" href="/#preise">Zum Preis-Rechner</a>
    </div>
  </div></section>

  <section class="sec faq"><div class="wrap">
    <h2>Fragen aus {e(n)}.</h2>
    {''.join(f'<details{" open" if k == 0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for k, (q, a) in enumerate(faq))}
  </div></section>

  <section class="sec"><div class="wrap">
    <div class="cta-box">
      <div><h2>Raum frei in {e(n)}?</h2><p>Rufen Sie an oder schicken Sie Fotos per WhatsApp. Die Besichtigung ist kostenlos.</p></div>
      <div class="ctas"><a class="btn btn-dark" href="tel:{PHONE_TEL}">{PHONE_SVG}{PHONE_DISPLAY}</a><a class="btn btn-wa" href="https://wa.me/{WA}">WhatsApp</a></div>
    </div>
  </div></section>

  <section class="sec"><div class="wrap">
    <h2>Auch in Ihrer Nähe.</h2>
    <ul class="near">{near}</ul>
  </div></section>
</main>
<footer class="c-foot"><div class="wrap">
  <span>© {date.today().year} RatzFatz Entrümpelung</span>
  <nav aria-label="Rechtliches"><a href="/">Startseite</a><a href="/impressum.html">Impressum</a><a href="/datenschutz.html">Datenschutz</a></nav>
</div></footer>
<div class="mbar"><a class="btn btn-lime" href="tel:{PHONE_TEL}">Anrufen</a><a class="btn btn-wa" href="https://wa.me/{WA}">WhatsApp</a></div>
</body>
</html>
'''

def main():
    for i, c in enumerate(CITIES):
        d = os.path.join(ROOT, "entruempelung", c["slug"])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(page(c, i))
    today = date.today().isoformat()
    urls = [(BASE + "/", "1.0")] + [(f"{BASE}/entruempelung/{c['slug']}/", "0.8") for c in CITIES]
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for u, pr in urls:
            f.write(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>\n")
        f.write("</urlset>\n")
    print(f"{len(CITIES)} Ortsseiten + sitemap.xml erzeugt")

if __name__ == "__main__":
    main()
