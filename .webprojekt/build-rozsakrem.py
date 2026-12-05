"""Buildless Rózsakrém aloldalak: python3 .webprojekt/build-rozsakrem.py."""
from pathlib import Path
from html import escape
from urllib.parse import urlencode
import json

ROOT = Path(__file__).resolve().parent.parent
HOME = 'koncepcio-4-rozsakrem.html'
DATA = json.loads((ROOT / 'assets/kinalat.json').read_text())
CATEGORIES = [
    ('osszes', 'Sütemények és torták', 'sutemenyek.html', 'Süteményt szeretnék rendelni', 'sutemeny', 'Nézz körül a sütemények és torták között. Válaszd ki, mi illik az alkalmadhoz, és mondd el, miből mennyit szeretnél.'),
    ('edes', 'Édes sütemények', 'edes-sutemenyek.html', 'Süteményt szeretnék rendelni', 'sutemeny', 'Krémes szeletek, apró falatok és egyedi desszertek. Válassz a saját süteményfotóim közül, a mennyiséget pedig add meg a rendelési űrlapon.'),
    ('sos', 'Sós sütemények', 'sos-sutemenyek.html', 'Sós süteményt szeretnék rendelni', 'sutemeny', 'Sós finomságokat keresel a vendégváró asztalra? Írd meg, milyen válogatást és hány darabot szeretnél. A pontos választékot veled egyeztetem.'),
    ('torta', 'Torták', 'tortak.html', 'Tortát szeretnék rendelni', 'torta', 'Szülinapra, ünnepre vagy egy különleges alkalomra. A tortát az elképzelésedhez igazítom: mondd el, milyen ízeket, díszítést és hány szeletet szeretnél.'),
    ('eskuvo', 'Esküvői desszertek', 'eskuvoi-desszertek.html', 'Esküvői desszerteket szeretnék rendelni', 'rendezveny', 'Válogass desszerteket a nagy napra, és add meg a tervezett mennyiségeket. A helyszínt, a létszámot és a tálalást is egyeztetem veled.'),
    ('unnepi', 'Ünnepi finomságok', 'unnepi-finomsagok.html', 'Ünnepi süteményt szeretnék rendelni', 'sutemeny', 'Ismerős kedvencek a közös ünnepléshez. Válaszd ki a finomságokat, és írd meg, miből mennyit szeretnél az asztalra.')
]


def icon(name):
    cls = 'brand-mark' if name == 'brand' else 'ico'
    return f'<svg class="{cls}" aria-hidden="true"><use href="#{name}"/></svg>'


def photo_note():
    return '''<section class="photo-note shell" aria-label="A fényképekről"><h2>Valódi sütik, saját fotók</h2><p>A fényképeken a saját készítésű süteményeimet mutatom meg. A katalógus egységes képei saját fotóim AI-val szerkesztett változatai, közös háttérrel és elrendezéssel. Az esküvői fotókat az eredeti környezetükben láthatod.</p></section>'''


SYMBOLS = (ROOT / '.webprojekt/fragments/symbols.html').read_text().replace('</defs>', '''
<symbol id="phone" viewBox="0 0 24 24"><path d="m7 3 3 5-2 3q2 4 5 5l3-2 5 3-1 4C10 23 1 14 3 4z"/></symbol>
<symbol id="mail" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 6 9 7 9-7"/></symbol>
</defs>''')


def contact_panel():
    c = DATA['contacts']
    phone = c.get('phone')
    email = c.get('email')
    facebook = c.get('facebook')
    phone_label = '+36 '+phone[3:5]+' '+phone[5:8]+' '+phone[8:] if phone and phone.startswith('+36') and len(phone) == 12 else phone
    phone_content = f'<a href="tel:{escape(phone)}">{escape(phone_label)}</a>' if phone else 'Még nem elérhető'
    email_content = f'<a href="mailto:{escape(email)}">{escape(email)}</a>' if email else 'Még nem elérhető'
    messenger = ''
    if facebook:
        messenger = f'''<a class="messenger-button" href="{escape(facebook)}" target="_blank" rel="noopener noreferrer" aria-label="Üzenetet írok Messengerben (új ablakban)" title="Üzenetet írok Messengerben"><svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3C8.3 3 2 8.8 2 16c0 4.1 2.1 7.7 5.3 10.1V31l4.7-2.6c1.3.4 2.6.6 4 .6 7.7 0 14-5.8 14-13S23.7 3 16 3Zm1.5 17-3.6-3.9-7 3.9 7.7-8.2 3.7 3.9 6.9-3.9Z"/></svg></a>'''
    return f'''<aside class="contact-panel" id="kapcsolat" aria-labelledby="contact-heading">
<h2 id="contact-heading">Inkább beszélnél velem?</h2><p>Telefonon, e-mailben vagy üzenetben is elmondhatod, mit szeretnél. A részleteket veled egyeztetem.</p>
<div class="contact-method">{icon('phone')}<div><span>Telefon</span><strong>{phone_content}</strong></div></div>
<div class="contact-method">{icon('mail')}<div><span>E-mail · átmeneti cím</span><strong>{email_content}</strong></div></div>
<div class="contact-method">{messenger}</div>
<div class="contact-meta"><p><strong>Előrendelés</strong><br>Sütemények és torták: legalább 7 nap.<br>Esküvő és egyéb rendezvény: legalább egy hónap.</p><p><strong>Átvétel</strong><br>Aggteleken egyeztetett időpontban, Miskolcon hetente egyszer ingyenesen.</p></div></aside>'''


def shell(title, description, main, page_class):
    return f'''<!doctype html>
<html lang="hu"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow"><meta name="description" content="{escape(description, quote=True)}"><title>{escape(title)} | Vaj &amp; Morzsa</title><link rel="stylesheet" href="assets/rozsakrem.css"><link rel="stylesheet" href="assets/rozsakrem-aloldalak.css"><script src="assets/kinalat.js" defer></script><script src="assets/rozsakrem.js" defer></script></head>
<body id="teteje" class="{page_class}"><a class="skip" href="#fo">Ugrás a tartalomhoz</a>{SYMBOLS}
<div class="demo"><div class="shell demo-inner"><span><b>DEMO</b> Munkanév. A rendelést itt kipróbálhatod, valódi igényt nem küldesz el.</span><a href="{HOME}">Főoldal</a></div></div>
<header class="shell top"><a class="wordmark" href="{HOME}" aria-label="Vaj és Morzsa, főoldal">{icon('brand')}Vaj &amp; Morzsa</a><button class="menu" type="button" aria-expanded="false" aria-controls="nav">{icon('menu-ico')}Menü</button><nav id="nav" aria-label="Főmenü"><a href="sutemenyek.html">Sütemények</a><a href="{HOME}#boxok">Sütiboxok</a><a href="eskuvoi-desszertek.html">Esküvők és rendezvények</a><a class="pill header-cta" href="{HOME}#rendeles">Rendelés és átvétel</a></nav></header>
<main id="fo" class="shell">{main}</main>
{photo_note()}<footer class="shell foot"><a class="wordmark" href="{HOME}">{icon('brand')}Vaj &amp; Morzsa</a><div class="footlinks"><a href="sutemenyek.html">Sütemények</a><a href="{HOME}#rendeles">Rendelési tudnivalók</a><a href="rendeles.html#kapcsolat">Kapcsolatfelvétel</a></div></footer></body></html>'''


def order_url(category, kind, product=None):
    args = {'tipus': kind, 'kategoria': category}
    if product:
        args['termek'] = product['id']
    return 'rendeles.html?' + urlencode(args)


def product_image(product, category):
    # Az esküvői oldalon az eredeti termékfotók is megmaradnak.
    if category == 'eskuvo':
        return product.get('originalImage', product['image'])
    return product['image']


def catalog_page(category):
    key, title, filename, cta, kind, intro = category
    products = [p for p in DATA['products'] if key == 'osszes' or key in p['categories']]
    photos = [p for p in products if not p['illustration']][:2] or products[:1]
    visual = ''.join(f'<img src="{product_image(p, key)}" alt="{escape(p["name"])}" fetchpriority="high">' for p in photos)
    wedding = ''
    if key == 'eskuvo' and DATA.get('weddingGallery'):
        gallery = DATA['weddingGallery']
        visual = f'<img src="{gallery[0]["src"]}" alt="Saját sütemények egy valódi esküvő desszertasztalán" fetchpriority="high"><img src="{gallery[6]["src"]}" alt="Esküvői pohárdesszertek">'
        wedding_photos = ''.join(f'<a href="{g["src"]}" target="_blank" rel="noopener" aria-label="{escape(g["alt"])} – nagyobb kép új ablakban"><img src="{g["src"]}" alt="{escape(g["alt"])}" loading="lazy"></a>' for g in gallery)
        wedding = f'''<section class="wedding-reference" aria-labelledby="wedding-reference-title"><div class="section-head"><h2 id="wedding-reference-title">Egy valódi esküvő desszertasztala</h2><p>Ezek a fotók egy igazi esküvőn készültek, a saját süteményeimmel és desszertjeimmel.</p></div><div class="wedding-gallery">{wedding_photos}</div><div class="serving-note"><h3>Tálalás és dekoráció</h3><p>A képeken látható tálcák, kínálók, tortaállványok és dekorációs elemek igény szerint kérhetők. Ezeket az esemény után vissza kell adnod; az átadás és a visszahozatal részleteit előre egyeztetem veled.</p></div></section>'''
    tabs = ''.join(f'<a href="{c[2]}"'+(' aria-current="page"' if c[0] == key else '')+f'>{"Összes" if c[0] == "osszes" else c[1]}</a>' for c in CATEGORIES)
    cards = []
    for p in products:
        product_kind = 'torta' if 'torta' in p['categories'] else kind
        url = order_url(key, product_kind, p)
        badge = '<span class="demo-tag">Látványillusztráció</span>' if p['illustration'] else ''
        note = '<p></p>' if p['illustration'] else ''
        image_class = 'demo-image' if p['illustration'] else 'catalog-shot' if key != 'eskuvo' else ''
        cards.append(f'''<article class="product-card"><a class="product-photo" href="{escape(url)}" aria-label="{escape(p['name'])} – rendelési űrlap"><img src="{product_image(p, key)}" alt="{escape(p['name'])}" class="{image_class}" width="1200" height="900" loading="lazy">{badge}</a><h2>{escape(p['name'])}</h2>{note}<a class="textlink" href="{escape(url)}">{'Ezt a tortát szeretném' if product_kind == 'torta' else 'Ezt szeretném rendelni'}</a></article>''')
    sparse = ' sparse' if len(products) < 3 else ''
    gallery_link = '<a class="textlink wedding-jump" href="#wedding-reference-title">Megnézem az esküvői desszertasztalt</a>' if wedding else ''
    main = f'''<nav class="breadcrumbs" aria-label="Morzsamenü"><a href="{HOME}">Főoldal</a><span aria-hidden="true">/</span><span>{title}</span></nav>
<section class="catalog-intro" aria-labelledby="catalog-title"><div><h1 id="catalog-title">{title}</h1><p>{intro}</p><a class="pill" href="{escape(order_url(key, kind))}">{cta}</a>{gallery_link}</div><div class="catalog-visual">{visual}</div></section>
<section class="catalog-section" aria-label="Képes kínálat"><nav class="category-nav" aria-label="Süteménykategóriák">{tabs}</nav><div class="catalog-grid{sparse}">{''.join(cards)}</div></section>
{wedding}<section class="catalog-finish"><div><h2>Megvan, mi legyen?</h2><p>Add meg a fajtákat, a mennyiségeket és az alkalmat. Az elképzelésed alapján egyeztetem veled a részleteket.</p></div><a class="pill" href="{escape(order_url(key, kind))}">{cta}</a></section>'''
    return filename, shell(title, intro, main, 'catalog-page')


def order_page():
    main = f'''<nav class="breadcrumbs" aria-label="Morzsamenü"><a href="{HOME}">Főoldal</a><span aria-hidden="true">/</span><a href="sutemenyek.html">Sütemények</a><span aria-hidden="true">/</span><span>Rendelési igény</span></nav>
<section class="order-intro"><h1 id="order-title">Süteményt szeretnék rendelni</h1><p id="order-intro">Válaszd ki, miből mennyit szeretnél. Az elképzelésed alapján egyeztetem veled az árat, az átvételt és a többi részletet.</p><a class="textlink contact-jump" href="#kapcsolat">Telefonon vagy üzenetben egyeztetnék</a></section>
<div class="order-layout"><div><noscript><p class="form-note">Az összeállítóhoz engedélyezd a JavaScriptet, vagy keress a melletted látható elérhetőségeimen.</p></noscript>
<form class="order-form" id="order-form" novalidate>
<fieldset><legend>Mit készítsek neked?</legend><div class="box-options" id="box-options" hidden><label for="box-size">A sütibox mérete<select id="box-size" name="box-size"><option value="12">12 darabos</option><option value="24">24 darabos</option><option value="36">36 darabos</option></select></label><p class="field-help">Legalább kétféle süteményt válassz, fajtánként legalább 6 darabot.</p><p class="box-status" id="box-status" role="status"></p></div>
<div class="product-rows" id="product-rows"></div><button class="add-item" id="add-item" type="button">Másik süteményt is kérek</button>
<div class="order-fields" style="margin-top:18px"><label class="full-field" id="cake-slices-field" hidden>Hány szeletes legyen egy torta?<input id="cake-slices" type="number" min="1" step="1" inputmode="numeric" name="cake-slices"></label><label class="full-field">Íz, díszítés vagy egyéb elképzelés<textarea name="details" id="order-details" rows="3" placeholder="Írd le, mire gondoltál…"></textarea></label></div></fieldset>
<fieldset><legend>Milyen alkalomra készülsz?</legend><div class="order-fields"><label>Alkalom<select id="order-occasion" name="occasion" required><option value="birthday">szülinapra</option><option value="visit">vendégségbe viszem</option><option value="wedding">esküvő</option><option value="event">egyéb rendezvény</option><option value="just-because">csakúgy</option></select></label><label><span id="date-label">Tervezett dátum</span><input id="order-date" name="date" type="date" required></label><label>Átvétel<select id="order-place" name="place"><option>Aggtelek</option><option>Miskolc</option><option>Egyéb, egyeztetéssel</option></select></label><label id="guest-field" hidden>Vendégek száma<input id="order-guests" name="guests" type="number" min="1" step="1" inputmode="numeric"></label><label id="venue-field" class="full-field" hidden>A rendezvény helyszíne<input id="order-venue" name="venue" autocomplete="off"></label><div id="serving-field" class="full-field" hidden><label class="checkbox-field"><input id="order-serving" name="serving" type="checkbox">Kínálókat és dekorációs elemeket is szeretnék</label><p class="field-help">A kiegészítőket az esemény után vissza kell adnod; a részleteket előre egyeztetem veled.</p></div></div></fieldset>
<fieldset><legend>Hol érjelek el?</legend><div class="order-fields"><label class="full-field">Neved<input id="customer-name" name="name" autocomplete="name" required></label><label>E-mail-címed<input id="customer-email" name="email" type="email" autocomplete="email"></label><label>Telefonszámod<input id="customer-phone" name="phone" type="tel" autocomplete="tel"></label><p class="field-help full-field" id="contact-help">Legalább az e-mail-címedet vagy a telefonszámodat add meg.</p></div></fieldset>
<p class="form-error" id="form-error" role="alert" hidden></p><p class="form-note">Ez egy előnézet. Az adataidat nem küldöd el, az összeállításod csak ezen az oldalon jelenik meg.</p><button class="pill" type="submit">Összesítés megtekintése</button></form>
<section class="order-summary" id="order-summary" tabindex="-1" aria-labelledby="summary-heading" hidden><h2 id="summary-heading">Ezt állítottad össze</h2><div id="summary-content"></div><p class="summary-note">Ez még nem elküldött vagy visszaigazolt rendelés. Az űrlap mellett telefonon, e-mailben és Messengerben is elérsz.</p></section></div>{contact_panel()}</div>'''
    return shell('Rendelési igény', 'Állítsd össze a sütemény- vagy tortarendelési igényedet, vagy keress telefonon, e-mailben és Messengerben.', main, 'order-page')


if __name__ == '__main__':
    (ROOT / 'assets/kinalat.js').write_text('window.ROZSAKREM_DATA = '+json.dumps(DATA, ensure_ascii=False)+';\n')
    for category in CATEGORIES:
        filename, content = catalog_page(category)
        (ROOT / filename).write_text(content)
    (ROOT / 'rendeles.html').write_text(order_page())
    print('6 képes kínálati aloldal és a rendelési oldal elkészült.')
