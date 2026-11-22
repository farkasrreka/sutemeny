# Második koncepciókör, ellenőrzés

Dátum: 2026. november 22.

## Elkészült
- 4. Rózsakrém: gazdag rózsaszín hero, egymásra rétegzett kivágott sütemények, átfedő alkalomtervező, öt képes kategória és két ajánlati út.
- 5. Vajrózsa műhely: bézs vászon, nagy péksütemények, rózsaszín kockás textil és rajzolt sütőeszközök, különböző méretű kategóriacsempék.
- 6. Édes kirakat: lapozható, rétegzett süteménykirakat, képes mozaik és szűrők, választható boxméretek és rendezvényes bemutató.
- Új `index.html` a három új oldallal, mobil/asztali előnézettel és a korábbi kör hivatkozásaival. A régi választó `index-elso-kor.html` néven megmaradt.

## Böngészőben ellenőrizve
- Mindhárom új teljes oldal 1440 px széles asztali és 375 px széles mobil nézetben.
- Mobilon a dokumentum szélessége mindháromnál 375 px; nincs vízszintes túlfutás. A szöveg és a két vásárlói útvonal a süteménykompozíció előtt olvasható.
- Mindhárom mobil menü nyílik, az aria-expanded állapot változik, Escape bezárja.
- A Rózsakrém alkalomválasztójából az Esküvő és a Miskolc választás helyesen kerül a rendezvényes DEMO tervezőbe. A korai dátum hibás, a megfelelő dátummal és 30 fővel helyi összesítés készül.
- A Vajrózsa sós kategóriája a megfelelő új képpel nyílik. A saját sütibox DEMO űrlapja tesztadatokkal, 24 darabos mérettel, miskolci átvétellel összesítésig végigpróbálva.
- A dátummezők minimuma a vizsgálatkor 2026. november 29., budapesti idő szerint 7 nappal később.
- Az Édes kirakat következő gombja képet és feliratot vált. Az Alkalmak szűrő két megfelelő kategóriát hagy láthatóan. A 24 darabos boxhoz a 6+7+11 példát mutatja és átadja ezt a méretet a tájékoztató párbeszédablaknak.
- A választó mindhárom új mobil előnézete a megfelelő oldalt nyitja. A mobil iframe 375 px széles, az asztali kapcsoló széles nézetet ad, az Escape bezárja az előnézetet.
- A frissített kategóriaképek és párbeszédablakok a végleges fájlokból ellenőrizve. A nyitó áttűnéseket kikapcsoltuk, így a címek és képek az első képkockában is teljes kontraszttal jelennek meg, az iframe előnézetben is.
- A végső választóoldali böngészőnaplóban nincs JavaScript-hiba.

## Forrásellenőrzés
Mind a négy új/frissített oldalon egyetlen h1 van. Az ID-k egyediek, a helyi fájlhivatkozások és a belső horgonyok léteznek, a képeknek van megfelelő alt attribútumuk (a feliratozott dekorációké üres). A négy inline script szintaxisa ellenőrizve. Valódi kérésküldés és böngészős rendelésmentés nincs.

## Képek és promptok
Az öt új RGBA PNG a beépített `image_gen` eszközzel készült, valódi átlátszó háttérrel kért DEMO látványillusztráció. A projektbe másolva:
- `/Users/reka/süti/images/round2/cupcake.png`
- `/Users/reka/süti/images/round2/cake.png`
- `/Users/reka/süti/images/round2/pastries.png`
- `/Users/reka/süti/images/round2/savory.png`
- `/Users/reka/süti/images/round2/celebration-cake.png`

A teljes végleges promptkészlet, a forrás- és célútvonalak: `.webprojekt/imagegen-round2.json`. A képek nem valódi termékfotók és nem igazolt kínálat. A prototípus ezt jelzi; az éles oldalon saját képek szükségesek.

## Terjedelem
Továbbra is kezdőoldali koncepciók készültek. A teljes boxösszeállító, az éles aloldalak, az admin és a háttérrendszer a brief későbbi megvalósítási fázisa. A mostani felületek valódi rendelést nem fogadnak.
