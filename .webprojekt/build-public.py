"""A kiválasztott Rózsakrém weboldal önálló, ellenőrzött publikálási csomagja."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re
import shutil
import hashlib

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / 'public'
HOME = 'koncepcio-4-rozsakrem.html'
PAGES = [HOME, 'sutemenyek.html', 'edes-sutemenyek.html', 'sos-sutemenyek.html',
         'tortak.html', 'eskuvoi-desszertek.html', 'unnepi-finomsagok.html', 'rendeles.html']


class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
        self.ids = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        for key in ('src', 'href', 'action'):
            if attrs.get(key):
                self.refs.append(attrs[key])


def resolve_local(ref, base):
    url = urlsplit(ref)
    if url.scheme or url.netloc or not url.path:
        return None
    if url.path.startswith('/'):
        raise ValueError(f'Gyökérhez kötött hivatkozás: {ref}')
    path = (base / unquote(url.path)).resolve()
    if not path.is_relative_to(ROOT):
        raise ValueError(f'A projekten kívülre mutató hivatkozás: {ref}')
    if not path.is_file() or path.is_symlink():
        raise ValueError(f'Hiányzó vagy nem támogatott fájl: {ref}')
    return path


def build():
    assets = set()
    html_pages = {}
    for filename in PAGES:
        source = ROOT / filename
        text = source.read_text()
        parser = References()
        parser.feed(text)
        if len(parser.ids) != len(set(parser.ids)):
            raise ValueError(f'Ismétlődő ID: {filename}')
        for ref in parser.refs:
            local = resolve_local(ref, source.parent)
            if local is None:
                continue
            if local.suffix.lower() == '.html':
                if local.name == 'index.html':
                    continue  # A munkaanyagok választóoldala nem kerül ki.
                if local.name not in PAGES:
                    raise ValueError(f'Nem kijelölt aloldalra mutató link: {ref}')
            else:
                assets.add(local)
        text = text.replace(HOME, 'index.html')
        text = re.sub(r'<a href="index.html">Koncepciók</a>', '<a href="index.html">Főoldal</a>', text)
        text = re.sub(r'<a href="index.html">Vissza a koncepciókhoz</a>', '', text)
        html_pages['index.html' if filename == HOME else filename] = text

    for css in list(assets):
        if css.suffix.lower() == '.css':
            for raw in re.findall(r'url\(\s*([^)]*?)\s*\)', css.read_text()):
                ref = raw.strip('\"\'')
                local = resolve_local(ref, css.parent)
                if local is not None:
                    assets.add(local)

    # A JS-ből kiválasztott termékek képei is ugyanazok, mint a statikus kínálatban.
    import json
    catalog = json.loads((ROOT / 'assets/kinalat.json').read_text())
    for product in catalog['products']:
        assets.add(resolve_local(product['image'], ROOT))
        if product.get('originalImage'):
            assets.add(resolve_local(product['originalImage'], ROOT))
    for photo in catalog.get('weddingGallery', []):
        assets.add(resolve_local(photo['src'], ROOT))

    # Új CSS/JS-tartalom új fájlnevet kap, így a böngésző nem tartja meg a régi verziót.
    asset_paths = {}
    for source in assets:
        relative = source.relative_to(ROOT)
        if source.suffix.lower() in {'.css', '.js'}:
            digest = hashlib.sha256(source.read_bytes()).hexdigest()[:12]
            relative = relative.with_name(f'{relative.stem}.{digest}{relative.suffix}')
        asset_paths[source] = relative

    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)  # Csak az automatikusan generált, Gitből kizárt kimenet.
    OUTPUT.mkdir()
    for filename, text in html_pages.items():
        for source, relative in asset_paths.items():
            original = source.relative_to(ROOT).as_posix()
            if original != relative.as_posix():
                text = text.replace(original, relative.as_posix())
        (OUTPUT / filename).write_text(text)
    for source in assets:
        relative = source.relative_to(ROOT)
        if relative.parts[0] not in {'assets', 'images', 'fonts'}:
            raise ValueError(f'Nem webes eszköz a csomagban: {relative}')
        dest = OUTPUT / asset_paths[source]
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, dest)
    (OUTPUT / '.nojekyll').write_text('')

    # A kész csomag minden helyi oldala, hivatkozása és horgonya ellenőrizve.
    parsed = {}
    for filename in html_pages:
        parser = References()
        parser.feed((OUTPUT / filename).read_text())
        parsed[filename] = parser
    for filename, parser in parsed.items():
        for ref in parser.refs:
            url = urlsplit(ref)
            if url.scheme or url.netloc:
                continue
            target = (OUTPUT / unquote(url.path)).resolve() if url.path else OUTPUT / filename
            if not target.is_relative_to(OUTPUT) or not target.is_file():
                raise ValueError(f'Hibás publikált hivatkozás: {filename}: {ref}')
            if url.fragment and target.name in parsed and url.fragment not in parsed[target.name].ids:
                raise ValueError(f'Hiányzó horgony: {filename}: {ref}')
    forbidden = [p for p in OUTPUT.rglob('*') if p.name == '.webprojekt' or p.suffix in {'.md', '.py'}]
    if forbidden:
        raise ValueError(f'Munkaanyag került a publikálási csomagba: {forbidden}')
    print(f'Publikálható: {len(html_pages)} oldal, {len(assets)} eszköz. Minden helyi hivatkozás érvényes.')


if __name__ == '__main__':
    build()
