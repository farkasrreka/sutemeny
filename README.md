# Sütemény — Rózsakrém előnézet

Magyar nyelvű, statikus weboldal-prototípus. A kiválasztott arculat a Rózsakrém; a Vaj & Morzsa munkanév.

A kínálati oldalak és az űrlap kipróbálhatók. Az űrlap helyi összesítést készít, valódi rendelést nem küld és nem tárol.

## Helyi előnézet

```sh
python3 -m http.server 8765 --bind 127.0.0.1
```

Nyitóoldal: `http://127.0.0.1:8765/koncepcio-4-rozsakrem.html`.

Az aloldalak és elérhetőségek forrása az `assets/kinalat.json`; újragenerálás:

```sh
python3 .webprojekt/build-rozsakrem.py
```

## Megosztható webhely

Előnézet: [farkasrreka.github.io/sutemeny](https://farkasrreka.github.io/sutemeny/).

A GitHub Pages workflow a `main` ágra történő feltöltéskor automatikusan elkészíti a `public/` mappát, ellenőrzi a hivatkozásokat, és ezt a csomagot publikálja.

```sh
python3 .webprojekt/build-public.py
```

A megosztott webhely kezdőoldala a kiválasztott Rózsakrém. A publikált csomagba csak a nyolc aktuális oldal és a szükséges webes eszközök kerülnek. A briefek, ellenőrzési jegyzetek, eredeti fotók és korábbi koncepciók a forrásrepóban maradnak, a webhely nem szolgálja ki őket. A `public/` generált kimenet, a Git nem követi.

A rendelés még ezen a megosztott előnézeten is csak kipróbálható. A végleges e-mail-cím, sós termékfotók, árak, allergénadatok és a rendelést fogadó háttérrendszer további munkát igényelnek.
