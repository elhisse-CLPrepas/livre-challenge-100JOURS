"""Contrôles des sources locales et de l’édition web effectivement publiée."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from html import escape
import json, hashlib
from PIL import Image

p=Path(__file__).resolve().parent
original=json.loads((p/'catalogue/affiches.json').read_text(encoding='utf-8'))
web=json.loads((p/'dist/catalogue.json').read_text(encoding='utf-8'))
expected={f'M{i:02}' for i in range(1,8)}|{f'S{i:02}' for i in range(1,29)}
for rows in (original,web):
    assert len(rows)==35 and {r['id'] for r in rows}==expected
    for m in range(1,8):
        assert [r['id'] for r in rows if r['module']==m]==[f'M{m:02}']+[f'S{i:02}' for i in range(m*4-3,m*4+1)]
    for r in rows:
        assert r['commentaire'].strip() and r['production'].strip(),r['id']
        with Image.open(p/'dist'/r['image']) as im: im.verify()

available=0
for r in original:
    path=p/r['original']
    if path.exists():
        assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256'],r['id']
        available+=1
assert available in (0,35),'Collection originale partielle : vérifier les copies locales.'
if available:
    assert len(list((p/'affiches/01-modules').iterdir()))==7
    assert len(list((p/'affiches/02-seances').iterdir()))==28
webmap={r['id']:r for r in web}
for r in original:
    if r['type']=='seance':
        assert webmap[r['id']]['image']==r['image'],f"Affiche de séance modifiée : {r['id']}"
assert webmap['M01']['archive']==original[0]
assert hashlib.sha256((p/'dist'/webmap['M01']['png']).read_bytes()).hexdigest()==webmap['M01']['sha256']
assert json.loads((p/'catalogue/edition-web.json').read_text(encoding='utf-8'))==web
assert json.loads((p/'dist/catalogue.js').read_text(encoding='utf-8').removeprefix('window.CHALLENGE_CATALOGUE=').removesuffix(';'))==web

class ResourceParser(HTMLParser):
    def __init__(self): super().__init__();self.ids=[];self.links=[];self.pages=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        for key in ('src','href'):
            if a.get(key): self.links.append(a[key])
        if 'book-page' in a.get('class','').split(): self.pages.append(a['id'])

parsers={}
for name in ('index.html','livre-integral.html'):
    parser=ResourceParser();parser.feed((p/'dist'/name).read_text(encoding='utf-8'));parsers[name]=parser
    assert len(parser.ids)==len(set(parser.ids)),f'IDs répétés dans {name}'
    for link in parser.links:
        url=urlsplit(link)
        if url.scheme or url.netloc: continue
        if url.path:
            assert (p/'dist'/unquote(url.path)).is_file(),f'{name} : {link}'
        elif url.fragment:
            assert url.fragment in parser.ids or (name=='index.html' and url.fragment in expected),f'{name} : ancre {link}'
assert set(parsers['livre-integral.html'].pages)==expected
book=(p/'dist/livre-integral.html').read_text(encoding='utf-8')
for r in web:
    assert escape(r['commentaire']) in book and escape(r['production']) in book,r['id']

workshops=json.loads((p/'catalogue/ateliers.json').read_text(encoding='utf-8'))
assert json.loads((p/'dist/ateliers.json').read_text(encoding='utf-8'))==workshops
assert json.loads((p/'dist/ateliers.js').read_text(encoding='utf-8').removeprefix('window.CHALLENGE_ATELIERS=').removesuffix(';'))==workshops
assert len(workshops['sessions'])==27 and len(workshops['complements'])==6
assert [r['session'] for r in workshops['sessions']]==list(range(1,28))
assert sum(bool(r['url']) for r in workshops['sessions'])==26
for r in workshops['sessions']+workshops['complements']:
    if r['url']: assert r['url'] in book,'Lien absent du livre intégral : '+r['name']
assert not workshops['sessions'][-1]['url'],'S27 ne doit pas annoncer un accès principal confirmé'

report=f'''# Vérification de la collection et de l’édition web

- 35 identifiants uniques dans les deux catalogues : 7 modules et 28 séances.
- Ordre vérifié : ouverture de module puis ses quatre séances.
- {available}/35 copies originales présentes et conformes aux empreintes SHA-256.
- Les 28 images de séance de l’édition web correspondent à la sélection d’origine.
- La nouvelle ouverture M01 conserve son affiche d’origine et ses métadonnées en archive.
- Catalogue JSON, script de catalogue et export local de l’édition web identiques.
- Les 35 images web sont décodables et accompagnées d’un commentaire et d’une production.
- Livre intégral : 35 pages, mêmes commentaires et productions que le lecteur.
- Ressources HTML et ancres locales présentes ; identifiants uniques.
- Répertoire des ateliers synchronisé : 26 accès principaux et 6 compléments, également présents dans le livre intégral.

Ce contrôle ne remplace pas une recette visuelle bureau/mobile. Le navigateur d’aperçu est indisponible (assistant de navigation introuvable). Aucun résultat visuel non observé n’est déclaré conforme.
'''
(p/'verification/controle.md').write_text(report,encoding='utf-8')
print(f'Contrôles réussis : 35 pages web, 28 affiches de séance, livre intégral ; {available} originaux conformes.')
