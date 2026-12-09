# BC Pro × HSL – tekoälylähettiläiden valmennus

Ehdotus valmennuksen rakenteeksi ja sisällöiksi diaesityksenä, jota voi selata selaimessa.

Sivu: https://mattiseise.github.io/BCPROXHSL/

## Selaaminen

- Seuraava dia: nuoli oikealle, välilyönti tai napsautus
- Edellinen dia: nuoli vasemmalle tai napsautus dian vasempaan kolmannekseen
- Koko näyttö: F
- Tiettyyn diaan pääsee osoitteella, esimerkiksi `#5`
- Tulostus tai PDF: selaimen tulostus tekee jokaisesta diasta oman sivunsa

## Rakenne

| Polku | Sisältö |
|---|---|
| `diat/slides/` | Diat, yksi tiedosto per dia |
| `diat/deck.css` | Diojen ulkoasu ja animaatiot |
| `diat/diat.json` | Esityksen nimi ja diojen järjestys |
| `site.css`, `site.js` | Katselusivun tyyli ja selaus |
| `build.py` | Kokoaa tiedostot yhdeksi sivuksi (`index.html`) |

## Päivittäminen

Diat tehdään Slides-esityksenä, ja tämä repo on niiden verkkoversio.

```
python build.py --tuo <esityksen project-kansio>
```

Komento tuo diat, jättää puhujamuistiinpanot pois ja kokoaa `index.html`:n. Pelkkä `python build.py` kokoaa sivun uudelleen kansion `diat/` sisällöstä.

`index.html` on koottu tiedosto. Älä muokkaa sitä käsin.
