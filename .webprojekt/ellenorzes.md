# A három koncepció ellenőrzése

Dátum: 2026. november 22.

## Elkészült kimenetek
- `index.html`: közös választó élő, kicsinyített előnézetekkel, teljes oldalas linkekkel és interaktív mobil/asztali előnézettel.
- `koncepcio-1-vasarnapi-asztal.html`: meleg, nyitott elrendezés, karakteres serif és papírszerű részletek.
- `koncepcio-2-zsalyas-muhely.html`: zöld, organikus megjelenés, íves képek és eltérő szekcióritmus.
- `koncepcio-3-edes-szalon.html`: ünnepi, légies tipográfia, matt fotókeret és meghívószerű felületek.

## Elvégzett ellenőrzések
- Mindhárom teljes oldal böngészős és képernyőképes ellenőrzése 1440 px széles asztali és 375 px széles mobil nézetben.
- Mobilon nincs vízszintes túlfutás; a hero szövege és mindkét CTA a fotó előtt van.
- A három mobil menü nyílik, aria-expanded állapota változik, Escape bezárja.
- Mindhárom kategóriaváltó ténylegesen frissíti a megjelenített kategóriát és a hozzá tartozó képet vagy illusztrációt.
- Az első irány sütiboxos tájékoztató párbeszédablaka nyílik és zárható. A második rendezvényes és a harmadik sütiboxos DEMO űrlapja helyi összesítésig végigpróbálva, kizárólag tesztadatokkal.
- A dátummezők minimuma a vizsgálatkor 2026. november 29., budapesti idő szerint hét nappal később. A második irányban a korábbi tesztdátum rangeUnderflow hibát eredményezett.
- A választó mindhárom mobil előnézete a megfelelő oldalt nyitja. A mobil iframe 375 px széles, az asztali kapcsoló széles nézetre vált, az Escape bezárja a párbeszédablakot.
- Mind a négy oldalon egy h1 van, az ID-k egyediek, a belső horgonyoknak van céljuk, a hivatkozott helyi képek/fájlok léteznek, a képeknek van alt szövegük.
- A nyolc inline script szintaxisa ellenőrizve. A prototípusokban nincs kérésküldés, rendelésmentés vagy böngészős adattárolás.
- A letöltött fontfájlok magyar ékezetei a betűkészlet cmap táblájából ellenőrizve; a hat betűcsalád hivatalos OFL licence helyben elmentve.

## A vizsgálat során javítva
- A Tailwind preflight felülírta a sima címsor-szabályokat: a saját alapstílusokat megőrző konfiguráció elkészült.
- A CDN inicializálása kész DOM-ra került. A beágyazott előnézetek saját CSS-t használnak, így nem futtatnak külön CDN-fordítót; a javítás utáni utolsó előnézetváltásoknál új JavaScript-kivétel nem jelent meg a naplóban.
- Az első irány galériaképének HTML magassága túl nagy képet eredményezett: CSS-ben automatikus magasságot kapott. Újramérve asztalon kb. 693 × 338 px, mobilon 337 × 204 px.

## A prototípus határai
A képek hangulatminták, a név munkanév. A második és harmadik irány űrlapja kizárólag helyi áttekintést készít; az első irány tájékoztató előnézetet ad. A teljes boxösszeállító, az éles aloldalak, a háttérrendszer és az admin a brief további fázisaihoz tartoznak.

A böngészős vizsgálat helyi HTTP-előnézeten történt. Az alkalmazáson belüli böngésző a file protokollú navigációt nem engedi, ezért közvetlen fájlmegnyitást ezen a felületen nem ellenőriztünk. A HTML, a képek és a fontok a projektmappában vannak; a fő elrendezés és az interakciók saját inline CSS/JS alapján működnek.
