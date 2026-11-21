# Codex fejlesztési brief v1.0

**Projekt:** kézműves süteményes vállalkozás weboldala  
**Munkanév:** Vaj & Morzsa (CSAK HELYŐRZŐ, végleges márkanév még nincs)  
**Nyelv / piac:** magyar, Magyarország; Aggtelek és Miskolc környéke  
**Elsődleges cél:** bemutatkozás, új vásárlók elérése, rendezvényes ajánlatkérések, ünnepi és egyedi sütiboxok rendelési igényeinek kezelése  
**Prioritás:** alacsony havi fenntartási költség, könnyű saját szerkeszthetőség, mobilbarát megjelenés  
**Dátum:** 2026. november 10.

> **Fontos:** Ne fejlessz kész, élesben rendelést felvevő oldalt valós üzleti és adatvédelmi információk, jogi tájékoztatók és tesztelés nélkül. A bizonytalan adatokat jól látható `DEMO` jelöléssel és konfigurálható helyőrzővel kezeld. Ne találj ki árakat, süteményeket, ügyfélvéleményeket vagy valós elérhetőségeket.

## 1. A vállalkozás

- Kézzel készített hagyományos és különleges édes és sós sütemények, torták, esküvői desszertek és desszertasztalok, karácsonyi/húsvéti és más szezonális sütiboxok.
- Erősségek: nagyon finom ízek, különleges kombinációk, igényes díszítés, széles választék, elérhető árak, egyedi kérések teljesítése.
- Jelenleg jórészt ismerősök és ismerősök ismerősei rendelnek Messengerben; az oldal célja a szélesebb közönség megszólítása.
- Saját fotó kevés van, később a megrendelő készít jó minőségű termékfotókat. Fejlesztéskor szép, de egyértelműen demo/helyőrző vizuális elemek használhatók.
- Nincs külön, hosszú „Rólunk” oldal.

## 2. Márka és dizájn

- **Márkanév:** nincs végleges; NEM tartalmazhatja kötelezően a „Mária” nevet. Legyen könnyen megjegyezhető, magyar, kedves vagy visszafogottan elegáns, utaljon a süteményekre. Véglegesítés előtt domain-, cégnév- és védjegyellenőrzés szükséges.
- **Stílus:** elegáns/prémium + házias/otthonos keveréke; természetes, meleg, tiszta, nem túlzsúfolt.
- **Színpaletta, kiindulás:** törtfehér `#F7F3EB`, homok `#E5D5BC`, karamell `#BCA083`, kakaóbarna `#6F5140`, zsálya `#A3A38A`. Kontraszt és akadálymentes olvashatóság fontosabb a pontos hex-kódoknál.
- **Tipográfia:** szép, elegáns címbetű (pl. Georgia / megfelelő serif), könnyen olvasható sans-serif törzsszöveg.
- **Logó:** egyszerű tipográfiai wordmark, legfeljebb egy apró motívum; működjön mobilon és egyszínű változatban is.
- **Főoldali hero:** három összehasonlító terv készült: A) teljes szélességű fotó; B) osztott szöveg + fotó; C) fotókollázs. A végleges választás MÉG NYITOTT. A B változat technikailag előnyös, de ne tekintsd automatikusan végleges döntésnek.
- **Szezonális megjelenés:** főoldali banner és kiemelt termékek manuálisan be/ki kapcsolhatók az adminban.
- Elsősorban mobilra tervezz, majd asztalira. Egyszerű navigáció, nagy fotók, jól látható CTA-k.

## 3. Oldalak és menü

1. **Főoldal:** fotós hero, két fő CTA („Süteményeink”, „Sütiboxok” / „Ajánlatkérés”), rövid előnyök, kategóriák, szezonális kiemelés, vásárlói vélemények, rendelési és átvételi információk.
2. **Süteményeink:** szűrhető galéria az alábbi kategóriákkal: Édes sütemények; Sós sütemények; Torták; Esküvői desszertek; Ünnepi finomságok. Nincs külön termék-adatlap: képre kattintva vagy érintve rövid leírás jelenik meg modalban; mobilon is teljesen működjön, billentyűzettel használható legyen.
3. **Sütiboxok:** fix összeállítású és egyedi összeállítású boxok; kérés leadása.
4. **Esküvők és rendezvények:** referenciaszekció/galéria, egyszerű ajánlatkérés (dátum, helyszín, alkalom, létszám, elképzelés, név, kapcsolattartás), fájlfeltöltés nélkül.
5. **Rendelés és kapcsolat:** rendelési szabályok, átvételi/kiszállítási lehetőségek, telefon, e-mail, Messenger és Facebook hivatkozások; adatvédelmi/jogi dokumentumok elérhetősége.
6. **Külön információs felület:** allergének / kötelező termékinformációk jól elérhetően, külön a fotógaléria minimalista kártyáitól.

Nem kell blog, felhasználói fiók, online bankkártyás fizetés vagy összetett webshop.

## 4. Süteménygaléria

- Képek és süteménynevek; rövid leírás a megnyíló információs panelen.
- A panel kérés szerint ne legyen tele kiírt allergénekkel, de az **allergén és egyéb kötelező tájékoztatás külön, jól hozzáférhető helyen rendelkezésre kell hogy álljon a megrendelés előtt**, a hatályos jogszabály szerint. Egy általános „jelezd az allergiádat” figyelmeztetés önmagában nem elegendő.
- Legalább egyszer szerepeljen jól látható figyelmeztetés: „Ételallergiád vagy ételintoleranciád van? Rendelés előtt mindenképpen jelezd, hogy egyeztethessünk az összetevőkről és az elkészítés lehetőségeiről.” Ne ígérj allergénmentességet, ha a keresztszennyeződés nem kizárható.
- A galéria kínálata különválik attól a kisebb kínálattól, amelyből egyedi sütiboxok összeállíthatók.

## 5. Sütiboxok

### 5/A Fix összeállítású boxok
- Adminban szerkeszthető neve, leírása, saját képe, tartalma, ára (HUF), elérhetősége, szezonális státusza.
- Csak a fix boxokhoz tartozik nyilvánosan megjelenített konkrét végső termékár.
- A vásárló rendelési **igényt** ad le; nem automatikusan elfogadott, kifizetett vásárlást.

### 5/B Egyedi összeállítású boxok
- Admin által beállítható elérhető méretek, kezdetben: **12 db, 24 db, 36 db**.
- Adminban külön megjelölt, boxba választható süteménylistából lehet építkezni.
- **Minimum két különböző süteményfajta** szükséges minden boxban.
- **Minden kiválasztott süteményfajtából legalább 6 db** kell.
- A minimum után a mennyiség 1-esével emelhető; például 7, 8, 11 darab is választható.
- A kiválasztott darabszámok összege **pontosan** a box kapacitása legyen. Hibás boxot ne lehessen elküldeni.
- 12 db-os boxnál emiatt pontosan 6+6 darab választható kétféle süteményből; más összetétel nem érvényes.
- A rendszer közérthetően mutassa az aktuális darabszámot és a hátralévő helyet, plusz a szabályok okát.
- Az egyedi box árára ne generáljon kitalált összeget; ajánlatkérés után, személyes visszaigazoláskor történik az árazás.
- Vegye figyelembe az aktív/inaktív, szezonális és elfogyott süteményeket.

## 6. Megrendelés / ajánlatkérés folyamata

- Vásárló regisztráció nélkül tölthet űrlapot.
- Kért adatok, és csak azok, amik ténylegesen szükségesek: név, e-mail, telefonszám, rendelés típusa/tartalma, választott dátum, átvételi mód, megjegyzés, allergiával vagy külön igénnyel kapcsolatos jelzés.
- Rendeltetéstől függően külön űrlap: fix box, egyedi box, esküvő/rendezvény.
- Rendelést minimum **7 nappal előre** lehet kérni. A szerveroldali és kliensoldali dátumellenőrzés is működjön `Europe/Budapest` időzónában; ne legyen hibás a nyári/téli óraátállásnál.
- A rendelés beérkezése **nem jelent automatikus visszaigazolást**; kapacitás/ár/egyedi kérések anyuka általi egyeztetése után válik elfogadottá.
- Az érdeklődő kapjon automatikus **beérkezési értesítést**, amely kimondja, hogy a rendelés még nem végleges.
- A vállalkozó kapjon automatikus e-mailt a rendelési adatokkal. A rendszer az adminban is tárolja a rendelést.
- Fizetés **készpénzzel vagy banki átutalással**; nagyobb rendelések esetén előleg egyeztetés alapján. **Nincs** automatikus online fizetés vagy kártyaelfogadás.
- A rendelés menete és véglegesítésének feltételei legyenek egyértelműek a felületen.

## 7. Átvétel és szállítás

- **Aggtelek:** személyes átvétel, részletek később, egyeztetéssel.
- **Miskolc:** heti egyszeri, fix napos, fix ponton történő **ingyenes átvétel**. Induló DEMO adat: **péntek 12:00–17:00; Miskolc, Mátyás király út 42.** EZ NEM MEGERŐSÍTETT CÍM, ÉLESÍTÉSKOR TILOS DEMO ADATKÉNT KINT HAGYNI.
- Egyéb napokon egyedi szállítás, egyeztetett díj ellenében. A díj megállapításának belső támpontja az Aggtelek–Miskolc oda-vissza út benzinköltsége, **6 l / 100 km** feltételezett fogyasztással; ne jelenjen meg becsült „végleges” díjként a vásárlónak.
- Az adminban módosítható a heti fix nap, helyszín, időablak, ingyenesség, illetve az egyéb szállítási/átvételi lehetőségek.
- A rendelés dátumára érvényes minimális előrendelési időt és az admin által kizárt napokat is ellenőrizni kell.
- Napi és időszakos rendelési szünet, szabadság, kapacitás miatti lezárás beállítható az adminban.

## 8. Adminfelület

- Jelszóval védett, első körben **egyetlen admin** szerepkör. Felesleges többszintű engedélyrendszer nem kell.
- Szerkeszthető: galéria, kategóriák, képek és leírások; fix boxok árai; boxba választható sütemények; boxkapacitások; szezonális banner és kiemelések; rendelhető/tiltott dátumok; átvételi adatok; vásárlói vélemények.
- Rendelési státuszok egyszerűek: `új`, `egyeztetés alatt`, `visszaigazolt`, `elkészítés alatt`, `átadott`, `lemondott`. Manuális státuszváltás, adminjegyzet, keresés/szűrés.
- Új rendeléskor emailértesítés, de kézi admináttekintés legyen az igazság forrása.
- Adminban könnyű kép feltöltés és automatikus optimalizálás; a publikus oldal gyors maradjon mobilon.
- Törlésnél figyelmeztetés, admin és kapcsolódó titkos kulcsok biztonságban, naplózás a kritikus állapotváltozásokhoz.

## 9. Szezonális kampányok

- Példák: karácsony, húsvét, Valentin-nap; tetszőleges későbbi kampány.
- Adminban **kézi** kapcsoló (aktív/inaktív), saját bannerfotó, cím, rövid szöveg, CTA, kiemelt boxok.
- Nem kell automatikus kezdő/záró időzítés az MVP-be.
- A szezonális termékek a kapcsolóval együtt elrejthetők; korábbi rendelések adatai megmaradnak.

## 10. Vásárlói vélemények

- Látogató beküldhet rövid értékelést névvel vagy keresztnévvel, értékelés szövegével; egyértelmű tájékoztatás a közzétételről.
- **Soha ne kerüljön azonnal nyilvánosságra**: alapállapot függőben, admin jóváhagyja/elutasítja.
- Spamvédelem: honeypot, sebességkorlát, beviteli hosszkorlát, biztonságos szövegmegjelenítés. Valótlan véleményeket és hamis értékelésszámot ne generálj.

## 11. Technikai és üzemeltetési követelmények

- **Az egyszerűség és a havi költség fontosabb, mint a túlméretezett architektúra.**
- Elsődleges javaslat: könnyű React/TypeScript + Vite frontend egy olcsó/ingyenes statikus hoszton, kis mennyiségű biztonságos szerveroldali funkcióval; menedzselt adatbázis/auth/képtárhely és tranzakciós levelezés. Kiinduló szolgáltatók például Cloudflare Pages, Supabase és szerveroldali e-mail-szolgáltatás. Az aktuális árakat, üzleti felhasználási feltételeket és free-tier korlátokat **bevezetés előtt ellenőrizni kell**. Ne feltételezd, hogy minden ingyenes csomag kereskedelmi célra korlátlanul használható.
- Kezdetben **nincs domain és tárhely**. Domainválasztás a márkanév után.
- Semmiképp ne tárolj adminjelszót vagy e-mail API-kulcsot a kliens kódjában.
- Űrlap-validáció és spamvédelem szerveroldalon is; hozzáférés-szabályozás az adatbázisban; HTTPS; hibatűrő e-mail-értesítés.
- A látogató soha ne lásson személyes rendelési adatokat. Kezeld a személyes adatokat csak a szükséges ideig, és biztosítsd a törlést/exportot.
- Valós környezetben szükséges adatkezelési tájékoztató, sütikezelés (ha van nem feltétlenül szükséges cookie), rendelési feltételek, vállalkozói adatok és a vonatkozó fogyasztóvédelmi/élelmiszer-jogi megfelelés ellenőrzése.
- Az allergén/élelmiszer-információs kialakítást élesítés előtt külön ellenőrizni kell: [36/2014. (XII. 17.) FM rendelet](https://net.jogtar.hu/jogszabaly?docid=A1400036.FM) és [EU Bizottság – távértékesített élelmiszerek információi](https://food.ec.europa.eu/food-safety/labelling-and-nutrition/food-information-consumers-legislation/distance-selling_en). A csak általános allergiafigyelmeztetés nem helyettesíti a kötelező termékadatokat.
- Képoptimalizálás, alapvető technikai SEO: egyedi meta cím/leírás, Open Graph, helyi kulcsszavak (Aggtelek, Miskolc), sitemap, strukturált adatok csak valós információkkal.
- Mobilon gyors, reszponzív, billentyűzettel használható, jó kontrasztú, akadálymentes felület.

## 12. Fázisok, hogy ne legyen túl drága

1. **Első fázis: kattintható prototípus**: egy kezdeti arculat, főoldal, galéria, sütibox UI (demo termékekkel), űrlapok és mobilnézet. Valós rendelést még ne fogadjon.
2. **Második fázis: működő háttérrendszer**: adatbázis, egyadminos kezelőfelület, rendeléskezelés, emailküldés, véleménymoderáció, szezonális banner, rendelési naptár.
3. **Harmadik fázis: tartalom és élesítés**: valódi fotók, végleges név/domain, valódi termékek/árak/címek, jogi dokumentumok, allergén-tájékoztatás, éles teszt és ellenőrzés.

## 13. Nyitott kérdések, amelyeket NEM szabad kitalálni

- A végleges márkanév, logó és domain.
- Végleges főoldali hero: A/B/C.
- Ügyfélszolgálati telefonszám, e-mail, Facebook/Messenger URL.
- Fix miskolci átadópont és időintervallum (most kizárólag DEMO), aggteleki pontos hely és idő.
- Az egyedi boxhoz választható valós sütik és fix boxok tényleges kínálata, árai.
- Konkrét képek, valódi vásárlói vélemények, számlázási/jogi adatok.
- A részletes allergén-/élelmiszer-információk és azok ellenőrzött közlési módja.
- Az egyedi szállítás eseti díjai és az előlegfeltételek.

## 14. Átvételi tesztek

- A látogató regisztráció nélkül adhat le rendelési/ajánlatkérési igényt, amit a rendszer nem nevez automatikusan megerősített rendelésnek.
- 12 darabos egyedi box: 6+6 sikeres; 5+7 sikertelen; 6+7 sikertelen; 6+6+0 sikertelen, ha a harmadik választás ténylegesen aktív; 24 darabos: 6+7+11 sikeres.
- A nem box-kompatibilis sütemény nem jelenik meg az összeállítóban.
- Tilos a 7 napon belüli átvétel, valamint az admin által tiltott nap.
- Egy új rendelés bekerül az adminba, a vásárló beérkezési értesítést kap, az admin értesül a rendelésről, és nem megy ki automatikus hamis visszaigazolás.
- Egy beküldött vélemény moderálásig nem látható.
- Szezonális kampány kikapcsolásakor a kiemelés eltűnik, a korábbi rendelésadatok megmaradnak.
- Mobilon nincs vízszintes görgetés, a galéria-modal, dátumválasztó és minden gomb működik.
- API-kulcsok nincsenek a publikus JavaScript-bundle-ben.
- Éles üzemmód nem indítható DEMO szállítási címmel vagy jogi tájékoztató nélkül.

---

## Ezzel indítsd a Codexet

> Egy magyarországi, kézműves süteményes vállalkozásnak fejlesztünk weboldalt. Olvasd el ezt a teljes briefet, és dolgozz fokozatosan. Elsőként készíts rövid technikai tervet, projektstruktúrát és részletes, reszponzív, kattintható **frontend prototípust** az itt megadott arculattal. A főoldali hero három elrendezése (A nagy fotó, B osztott, C kollázs) legyen bemutatható és összehasonlítható, a végleges még nincs kiválasztva. Készíts látványos galériát, működő frontend boxösszeállító validációt és a rendelési/ajánlatkérő űrlapok prototípusát. Valós rendelést ekkor még NE küldj és ne tárolj. A bizonytalan mezőket jelöld DEMO-ként. Ne használj felesleges paid szolgáltatást, nézd meg a várható havi fenntartási költségeket, és a backend létrehozása előtt részletezd, milyen külső fiókok és kulcsok szükségesek. A megoldás legyen egyszerűen továbbfejleszthető és biztonságos; ne próbálj mindent egyszerre megépíteni.
