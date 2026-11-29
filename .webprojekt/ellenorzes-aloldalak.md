# Rózsakrém aloldalak és rendelési prototípus — ellenőrzés

Dátum: 2026. november 29. Helyi előnézet: `http://127.0.0.1:8765/`.

- 8 oldal statikus ellenőrzése: főoldal, teljes kínálat, öt kategória, rendelési oldal. Egy H1 oldalanként, egyedi ID-k, létező helyi hivatkozások és képfájlok. Kategória-modal nincs.
- 20 választható kínálati tétel: 12 édes desszert, 2 leíró névvel szereplő torta, 6 megerősített nevű sós sütemény. A sós képek rajzos illusztrációként vannak jelölve.
- 14 saját termékfotó webes másolata és 11 valódi esküvői fotó. A kiválasztott főoldal és az új oldalak nem használnak korábbi idegen vagy generált termékfotót.
- 7 dátumteszt: 7 nap, egy naptári hónap, január 31., szökőév, rövidebb hónap, évváltás és a budapesti éjfélváltás.
- 11 mennyiségi teszt: egész és pozitív darabszám; hiányzó tétel; 12/24 darabos helyes összeállítás; azonos fajta több sorban; legalább két külön fajta; fajtánként 6 darab; pontos boxkapacitás.
- Böngészős végigpróbálás: Hólabda a kategóriából előválasztva; hozzáadott Linzerkarika; 6 és 8 darab helyi összesítése. Valódi beküldés nem történt.
- Tortás útvonal: 2 torta, tortánként 12 szelet; telefonszám e-mail nélkül is megfelelő kapcsolattartási adat.
- Esküvőre váltáskor a minimum 2026. december 29., a korábbi 2026. december 6-i dátum túl korai. Létszám és helyszín kötelezővé válik.
- Főoldali alkalomválasztóból esküvői útvonal: 40 Hólabda, 80 vendég, helyszín és kiegészítőigény helyi összesítése. A visszaadási tájékoztatás az összesítésben is megjelenik.
- Sütibox útvonal: két sorban ugyanaz a fajta hibát ad; 13 darab egy 12-es boxban hibát ad; 6+6 darab két külön fajtából elfogadott.
- Telefon `tel:+36303828353`, átmeneti e-mail `mailto:sutisuti@gmail.com`; Messenger-ikon név nélkül, akadálymentes megnevezéssel, `https://m.me/maria.juhasz.33483` hivatkozással. Telefonhívást, e-mailt vagy Messenger-üzenetet nem indítottam.
- Az esküvői galériában 11 kép látható. A tálcák, kínálók, tortaállványok és dekorációk kérhetősége és visszaadása külön szövegben szerepel. Saját fotók és minimális AI-utómunka tájékoztatás minden oldalon.
- 375 px mobilnézet: főoldal, teljes kínálat, sós, esküvői és ünnepi kategória, rendelési űrlap; vízszintes túlcsordulás nélkül. Mobil menü és Escape, valamint az elérhetőségekre mutató ugróhivatkozás működik.
- Asztalon az űrlap és a kapcsolati blokk egymás mellett jelenik meg. Az ideiglenes nézetméret visszaállítva; a böngészőben nem volt konzolhiba.

## Működési határ

Helyi, statikus prototípus. Az összesítés a képernyőn jelenik meg; nincs hálózati rendelésbeküldés, tárolás vagy automatikus üzenetküldés. A végleges e-mail-cím, sós termékfotók, árak és allergénadatok később pontosítandók.

## Karbantartás

Adatok és elérhetőségek: `../assets/kinalat.json`. A katalógus és az űrlap újragenerálása: `python3 .webprojekt/build-rozsakrem.py`. Közös arculat: `../assets/rozsakrem.css`; aloldalak: `../assets/rozsakrem-aloldalak.css`; űrlapműködés: `../assets/rozsakrem.js`.
