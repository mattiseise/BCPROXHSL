#!/usr/bin/env python3
"""Kokoaa diat yhdeksi verkkosivuksi (index.html).

Käyttö:
    python build.py                    kokoaa index.html:n kansion diat/ sisällöstä
    python build.py --tuo <kansio>     tuo ensin diat Slides-esityksen project-kansiosta

Tuonti jättää puhujamuistiinpanot (<aside>) pois, koska sivu ja repo ovat julkisia.
"""
import hashlib
import html
import json
import re
import shutil
import sys
from pathlib import Path

JUURI = Path(__file__).resolve().parent
DIAT = JUURI / "diat"
LOGO_VANHA = "project/ds/bcpro/assets/logo/bcpro-logo-white-tight.png"
LOGO_UUSI = "assets/bcpro-logo-white-tight.png"
ASIDE = re.compile(r"\s*<aside>.*?</aside>", re.S)


def tuo(lahde: Path) -> None:
    """Kopioi diat Slides-esityksen project-kansiosta ilman puhujamuistiinpanoja."""
    indeksi = json.loads((lahde / "deck.json").read_text(encoding="utf-8"))
    (DIAT / "slides").mkdir(parents=True, exist_ok=True)
    for vanha in (DIAT / "slides").glob("*.html"):
        vanha.unlink()
    for dia in indeksi["order"]:
        teksti = (lahde / "slides" / f"{dia}.html").read_text(encoding="utf-8")
        teksti = ASIDE.sub("", teksti).replace(LOGO_VANHA, LOGO_UUSI)
        (DIAT / "slides" / f"{dia}.html").write_text(teksti.strip() + "\n", encoding="utf-8", newline="\n")
    css = (lahde / "deck.css").read_text(encoding="utf-8")
    (DIAT / "deck.css").write_text(css, encoding="utf-8", newline="\n")
    tiedot = {"title": indeksi["title"], "order": indeksi["order"]}
    (DIAT / "diat.json").write_text(json.dumps(tiedot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    (JUURI / "assets").mkdir(exist_ok=True)
    shutil.copyfile(lahde / LOGO_VANHA.removeprefix("project/"), JUURI / LOGO_UUSI)


def versio(*polut: Path) -> str:
    summa = hashlib.sha256()
    for polku in polut:
        summa.update(polku.read_bytes())
    return summa.hexdigest()[:10]


def kokoa() -> None:
    tiedot = json.loads((DIAT / "diat.json").read_text(encoding="utf-8"))
    maara = len(tiedot["order"])
    osat = []
    for numero, dia in enumerate(tiedot["order"], start=1):
        teksti = (DIAT / "slides" / f"{dia}.html").read_text(encoding="utf-8").strip()
        if "<aside" in teksti:
            sys.exit(f"Diassa {dia} on puhujamuistiinpanot. Aja tuonti (--tuo), se poistaa ne.")
        teksti = teksti.replace(
            "<section ",
            f'<section lang="fi" aria-roledescription="dia" aria-label="Dia {numero} / {maara}" ',
            1,
        )
        teksti = teksti.replace('<div class="pageno"></div>', f'<div class="pageno" data-n="{numero}"></div>')
        osat.append(teksti)
    v = versio(DIAT / "deck.css", JUURI / "site.css", JUURI / "site.js")
    otsikko = html.escape(tiedot["title"])
    sivu = f"""<!DOCTYPE html>
<html lang="fi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{otsikko}</title>
<meta name="description" content="Ehdotus tekoälylähettiläiden valmennuksen rakenteeksi ja sisällöiksi.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%231A0530'/%3E%3Cpath d='M16 4l12 12-12 12L4 16z' fill='%239D7DFF'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;700&amp;display=swap">
<link rel="stylesheet" href="diat/deck.css?v={v}">
<link rel="stylesheet" href="site.css?v={v}">
</head>
<body>
<main id="nayttamo" aria-label="{otsikko}">
<div id="kangas">
{chr(10).join(osat)}
</div>
</main>
<nav id="ohjaimet" aria-label="Diojen selaus">
<button type="button" id="edellinen" aria-label="Edellinen dia">&#8249;</button>
<p id="laskuri" aria-live="polite">1 / {maara}</p>
<button type="button" id="seuraava" aria-label="Seuraava dia">&#8250;</button>
<button type="button" id="koko" aria-label="Koko näyttö">&#9974;</button>
</nav>
<noscript><p class="eijs">Diojen selaaminen tarvitsee JavaScriptin.</p></noscript>
<script src="site.js?v={v}"></script>
</body>
</html>
"""
    (JUURI / "index.html").write_text(sivu, encoding="utf-8", newline="\n")
    print(f"index.html koottu: {maara} diaa, versio {v}")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--tuo":
        tuo(Path(sys.argv[2]))
    elif len(sys.argv) != 1:
        sys.exit(__doc__)
    kokoa()
