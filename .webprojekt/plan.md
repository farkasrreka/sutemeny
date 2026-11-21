# Weboldal-generálási terv

## Brand brief összefoglaló
Kézműves sütemények Aggtelek és Miskolc környékére, meleg, otthonos és visszafogottan elegáns megjelenéssel. A sütiboxokat kereső helyi vásárlók és az esküvőt/rendezvényt szervezők egyformán fontosak. Mindhárom kezdőoldal osztott szöveg–fotó nyitórésszel készül; mobilon szöveg és két CTA, majd fotó. A fő cselekvés igény/ajánlatkérés, személyes véglegesítéssel.

## Felhatalmazás és kötöttségek
A felhasználó a jóváhagyott brief után kifejezetten kérte: „mehet a generálás, csinálj 3 féle koncepciót, legyenek eltérőek, de a briefben rögzítetthez közel állók”. E felhatalmazás alapján a három konkrét vizuális javaslatot önállóan dolgozzuk ki és valósítjuk meg. A három irányt az építés előtt a beszélgetésben is bemutattuk. A B nyitóelrendezés a brief szerint minden változatban megmarad, ezért az eltéréseket a többi tervezési tengely adja.

## Koncepció irányok

### 1. Vasárnapi asztal
- Paletta: meleg krém, sütőpapír, karamell és kakaóbarna.
- Fontok: DM Serif Display és DM Sans.
- Széles téglalapfotó, erős, tömör serif cím, levegős és nyitott szekciók, finom papírszerű részletek.
- A családi asztal otthonossága adja a személyiséget, az ünnepi kínálat ugyanannyi figyelmet kap.

### 2. Zsályás műhely
- Paletta: zsálya, mély növényzöld, törtfehér és meleg karamell.
- Fontok: Fraunces és Manrope.
- Lágy ívű álló fotó, barátságos, testesebb betűk, organikus formák, kerekded vezérlők és váltakozó teljes szélességű színmezők.
- A természetes, gondos kézműves elkészítésre épít, a kért világos és nyugodt hangulattal.

### 3. Édes szalon
- Paletta: vajszín, karamell, kakaó és visszafogott aranybarna részletek.
- Fontok: Cormorant Garamond és Source Sans 3.
- Légies, kalligrafikus serif címsorok, matt fotókeret, meghívót idéző téglalapok és nagy térközök.
- Ünnepibb karakter, továbbra is meleg és személyes; egyik célcsoport sem szorul háttérbe.

## Tervkritika
Nem három átszínezett sablon készül. Az eltérések: betűkarakter és vastagság, képformátum és arány, formanyelv, szekcióritmus, térközök és domináns szín. A krém alap indokolt, mert a brief kifejezetten kéri; általános SaaS kártyarendszert, túlzó luxusállításokat és díszítő statisztikákat nem használunk.

## Mi készül el
- Három önálló, reszponzív HTML kezdőoldal, Tailwind Play CDN támogatással és saját inline CSS-sel. Az alapvető elrendezés és működés CDN nélkül is maradjon használható.
- Helyben tárolt, DEMO-ként jelölt mintafotók a hozott anyagból, és lehetőség szerint helyi betűfájlok.
- Működő mobil menü, belső navigáció, kínálati kategóriák és DEMO ajánlatkérési előnézet; valós küldés és tárolás nélkül.
- `index.html` koncepcióválasztó.
- Helyi Git repó az első committal; publikálás nincs.

## Hogyan nézd meg a prototípusokat
Nyisd meg az `index.html` fájlt. A három önálló nézet:
- `koncepcio-1-vasarnapi-asztal.html`
- `koncepcio-2-zsalyas-muhely.html`
- `koncepcio-3-edes-szalon.html`

## Vázlatok
1. Széles, nyitott nyitás: [nagy tömör cím + 2 CTA | széles téglalapfotó], utána szabadon álló két ajánlat és kategóriasor.
2. Lágy műhely: [kerekded cím + 2 CTA | ívelt magas fotó], utána színmezőbe fogott két ajánlat és organikus ritmus.
3. Ünnepi szalon: [légies cím + 2 CTA | matt keretes fotó], utána meghívószerű két ajánlat és tágas, finom szerkezet.
