# Tervezési kiindulópont

Átnézés dátuma: 2026. november 21.
Állapot: a tervezés lezárva; a `.webprojekt/brief.md` tartalmát a felhasználó 2026. november 21-én jóváhagyta.

## Átnézett források

- `../codex_sutemenyes_weboldal_brief_v1.md`: részletes üzleti, funkcionális és fejlesztési kiindulóanyag, 2026. november 10-i dátummal.
- `../suti_weboldal_3_latvanyterv.html`: három kapcsolható főoldali nyitóelrendezés, asztali és mobil előnézettel. A HTML tartalmát, stílusait és működését forráskód alapján vizsgáltuk; böngészős vizuális teszt még nem történt.

A felmérés kezdetén a mappában ezen kívül nem volt külön fotóanyag, logó, terméklista, hiteles vásárlói vélemény vagy korábban jóváhagyott `.webprojekt/brief.md`. A forrásban említett saját fotók nincsenek csatolva.

## A hozott anyagból már ismert

- Új, magyar nyelvű weboldal készül egy kézműves süteményes vállalkozásnak Aggtelek és Miskolc térségében. Meglévő éles oldal nincs megadva.
- Kínálat: édes és sós sütemények, torták, esküvői desszertek, rendezvényes desszertasztalok és szezonális sütiboxok.
- Üzleti cél: új vásárlók elérése a jelenlegi ismerősi körön túl, valamint sütiboxigények és rendezvényes ajánlatkérések fogadása.
- Márkaígéret alapjai a leírás szerint: házias ízek, különleges kombinációk, igényes díszítés, egyedi kérések és elérhető árak. A fő megkülönböztető üzenetet még pontosítani kell.
- Hangulat: meleg, természetes, otthonos és visszafogottan elegáns. Mobilon is könnyen használható felület szükséges.
- A „Vaj & Morzsa” kizárólag munkanév; a végleges márkanév nyitott. A „Mária” név használata nem kötelező.
- A megadott krém–homok–karamell–kakaó–zsálya paletta kiindulási javaslat. Nem tekintjük minden pontos hex-kódját kötelező márkaszínnek. Kötelező betűtípus nincs megadva.
- Egyszerű tipográfiai logó az elképzelés; végleges logófájl nincs.
- Kevés saját fotó áll rendelkezésre a leírás szerint. A HTML Pexels-képei és beágyazott rajzos helyettesítői stílusminták.
- Fontos az alacsony fenntartási költség és a vállalkozó által kezelhető tartalom.

## Funkciók, amelyeket a tervezésnek meg kell őriznie

- Kategóriákra szűrhető süteménygaléria, rövid leírást megjelenítő, mobilon és billentyűzettel használható panellel; külön termékoldalak nélkül.
- Fix sütiboxok és egyedi boxösszeállító. Az utóbbi külön, adminban megjelölt kínálatból dolgozik.
- Egyedi box: kezdetben 12/24/36 darab; legalább két süteményfajta; kiválasztott fajtánként legalább 6 darab; utána egyesével növelhető mennyiség; pontos kapacitáskitöltés. A 12 darabos box ezért 6+6 összetételű.
- Csak a fix boxoknak van nyilvános végleges termékára. Az egyedi box személyes egyeztetéssel kap árat.
- Regisztráció nélküli igény- és ajánlatkérés; a beküldés még nem elfogadott rendelés. A beérkezési értesítés és a személyes visszaigazolás külön lépés.
- Minimum 7 napos előrendelés, tiltott napok és kapacitásszünetek figyelembevételével.
- Aggteleki személyes átvétel, heti egyszeri ingyenes miskolci átvétel és egyedileg egyeztetett szállítás. A pontos címek és időpontok még nem igazoltak.
- Esküvői/rendezvényes ajánlatkérés dátummal, helyszínnel, létszámmal és elképzeléssel; fájlfeltöltés nélkül.
- Egy admin, egyszerű rendeléskezelés, képszerkesztés helyett könnyű képfeltöltés, kézzel kapcsolható szezonális megjelenés, moderált vásárlói vélemények.
- Külön, könnyen elérhető allergén- és termékinformációs felület a hozott brief követelménye szerint. A konkrét tartalom és közlési mód élesítés előtt ellenőrizendő.
- Blog, vásárlói fiók és online bankkártyás fizetés nem szerepel az induló igények között. Hosszú, külön „Rólunk” oldal sem szükséges.

## Az interjúban rögzített döntések

- **Célcsoport-prioritás (2026. november 21.):** a felhasználó a 3. lehetőséget választotta: a helyi családok, vendégségre vagy ajándékba vásárlók, valamint az esküvőt/rendezvényt szervezők egyformán fontosak.
- **Ebből következő tervezési irány:** a főoldalon két jól felismerhető útvonal szükséges: sütiboxok és alkalmi sütemények, illetve esküvői/rendezvényes ajánlatkérés. Az utóbbi nem szorulhat kizárólag a láblécbe vagy egy távoli alsó szekcióba.
- **Nyitóelrendezés (2026. november 21.):** a felhasználó a B változatot választotta: osztott szöveg és fotó.
- **A brief egészével együtt jóváhagyott tervezői javaslat:** asztalon szöveg balra, fotó jobbra; mobilon a bemutatkozás és a két továbblépési lehetőség kerüljön a fotó elé. A gombok felirata: „Sütiboxok” és „Esküvők és rendezvények”.
- **A teljes brief jóváhagyása (2026. november 21.):** a felhasználó az „Igen, ez legyen a tervezési alap” lehetőséget választotta. A még hiányzó végleges tartalmakat a brief külön feladatként rögzíti.

## A három meglévő látványterv értelmezése

| Változat | Elrendezés | Tervezési előny | Függőség / tisztázandó |
| --- | --- | --- | --- |
| A | Nagy, teljes szélességű fotó, rajta szöveggel | Érzelmes, látványos nyitás | Megfelelő képkivágású saját fotó és minden képernyőn olvasható szöveg szükséges. |
| B — kiválasztva | Külön szövegblokk és fotó | Jól elkülönül az üzenet és a kép; kevesebb fotóval is tervezhető | A mobil előnézetben még a fotó megelőzi a szöveget; a jóváhagyott brief szöveg–gombok–fotó sorrendet ír le. |
| C | Több képből álló kollázs és szövegblokk | Egyszerre többféle süteményt mutathat | Több, egységes minőségű saját fotó szükséges. Mobilon a fő üzenet és gomb elé kerülő képek magasságát mérlegelni kell. |

Ezek egy közös arculati alap három elrendezésváltozatai. A B elrendezés kiválasztott irány, az A és C összehasonlítási referencia marad. A HTML saját színértékei részben eltérnek az írott brief kiinduló palettájától; ezeket a végleges irányban egységesíteni kell.

A mintában a mobil navigáció eltűnik; a későbbi tervben működő mobil menü szükséges. A mintaszövegek és gombok a végleges üzleti fókuszhoz igazítandók.

## Oldaltérkép összefoglalása

1. Főoldal: világos bemutatkozás, kínálat és fő cselekvés, kategóriák, sütiboxok, rendezvények, rendelés/átvétel röviden. Szezonális kiemelés csak aktív kampánynál; vélemények csak valódi, közzétehető tartalommal.
2. Süteményeink: kategóriák és galéria.
3. Sütiboxok: fix válogatások, egyedi összeállítás és az igénylés menete.
4. Esküvők és rendezvények: szolgáltatás, elérhető referenciák és ajánlatkérés.
5. Rendelés és kapcsolat: folyamat, határidők, átvétel, fizetés és elérhetőségek.
6. Allergén- és termékinformációk, valamint a szükséges jogi tájékoztató felületek.

A részletes, jóváhagyott menü és szekciósorrend a `brief.md` fájlban található. A főoldal két vásárlói útvonala egyenlő üzleti hangsúlyt kap, B nyitóelrendezéssel.

## Tartalom és nyitott döntések

- A célcsoport-prioritás tisztázott: mindkét kör egyformán fontos. A jóváhagyott CTA-stratégia a briefben olvasható.
- A B nyitóelrendezés kiválasztott. A márkanév továbbra is munkanév marad; a végleges névadás külön feladat.
- A hozott palettát kiindulási preferenciaként kezeli a jóváhagyott brief; kötelező pontos hex-kód vagy márkabetű nincs rögzítve.
- Az indulásra ténylegesen rendelkezésre álló termékfotók, kínálat és közzétehető referenciák még nem ismertek. A véleményszekcióhoz jelenleg nincs átadott tartalom.
- A pontos átvételi adatok, elérhetőségek, fix boxárak, jogi/vállalkozói adatok és termékinformációk későbbi tartalomfeladatok. A forrás DEMO címe nem használható igazolt adatként.
- Az első kattintható prototípus, a háttérrendszer és az élesítés külön fázis a hozott brief szerint. A mostani feladat a tervezés.
- Szolgáltatóválasztás, aktuális költség és jogi megfelelés ebben az áttekintésben nem került külső forrásból ellenőrzésre.

## Következő lépés

A jóváhagyott briefből elkészült három különböző kezdőoldal-koncepció: Vasárnapi asztal, Zsályás műhely és Édes szalon. A generálás állapota `prototypes_complete`; az `index.html` választóoldalról mindhárom teljes oldal és mobil előnézet elérhető. Következő lépés a felhasználói visszajelzés és az irány kiválasztása vagy részleteinek ötvözése.


## Második koncepciókör, 2026. november 22.

A felhasználó az első három irányt túl egyszerűnek találta; közülük az elsőt kedveli leginkább, de egyiket sem választotta ki. Két képes inspiráció alapján három új, részletgazdagabb, rózsaszín–bézs koncepciót kért. Elkészült a Rózsakrém (4), a Vajrózsa műhely (5) és az Édes kirakat (6), öt új körbevágott DEMO süteményillusztrációval. Az `index.html` a második kört mutatja, a régi választó `index-elso-kor.html` néven is elérhető. A korábbi három koncepció fájljai változatlanok. A következő lépés a felhasználói visszajelzés és az irány vagy annak részleteinek kiválasztása.


## Irányválasztás, 2026. november 23.

A felhasználó a Rózsakrém változatot választotta (második kör, első kártya; belső azonosító: 4). A további munka alapja a `koncepcio-4-rozsakrem.html`, Fraunces és DM Sans betűkkel, rózsaszín–bézs felületekkel és gazdag süteménykompozícióval. A választás a briefben és az állapotban rögzítve, az indexen megjelölve. A további koncepcióválasztás lezárult; a többi terv előzményként megmarad.
