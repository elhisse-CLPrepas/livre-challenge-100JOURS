"""Importer l’inventaire Markdown et conserver les accès non confirmés sans lien actif."""
from pathlib import Path
from urllib.parse import urlsplit
import json, re, sys, hashlib
ROOT=Path(__file__).resolve().parent
source=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT.parent/'liste-url-gh-pages-seances.md'
catalogue=ROOT/'catalogue/ateliers.json'
def link(cell):
    found=re.search(r'\[([^\]]+)\]\((https://[^)]+)\)',cell)
    return (found.group(1),found.group(2)) if found else ('','')
def validate(data):
    assert [r['session'] for r in data['sessions']]==list(range(1,28))
    assert sum(bool(r['url']) for r in data['sessions'])==26 and len(data['complements'])==6
    assert not data['sessions'][-1]['url']
    for r in data['sessions']+data['complements']:
        assert r['module']==(r['session']-1)//4+1
        if r['url']:
            u=urlsplit(r['url']);assert u.scheme=='https' and u.netloc=='elhisse-clprepas.github.io' and not u.query and not u.fragment
        assert r['repository'].startswith('https://github.com/elhisse-CLPrepas/')
if source.is_file():
    text=source.read_text(encoding='utf-8');sections=text.split('## 2. Sites associés aux dépôts parallèles')
    assert len(sections)==2,'Structure de l’inventaire non reconnue'
    sessions=[];extras=[]
    for line in sections[0].splitlines():
        cells=[c.strip() for c in line.strip().split('|')[1:-1]]
        if len(cells)!=5 or not re.fullmatch(r'0[1-7]',cells[0]) or not re.fullmatch(r'\d{2}',cells[1]):continue
        name,repo=link(cells[2]);_,url=link(cells[3])
        sessions.append(dict(session=int(cells[1]),module=int(cells[0]),name=name,repository=repo,url=url,status='available' if url else 'unconfirmed',observation=cells[4]))
    for line in sections[1].split('### Variante supplémentaire')[0].splitlines():
        cells=[c.strip() for c in line.strip().split('|')[1:-1]]
        if len(cells)!=4 or not re.fullmatch(r'\d{2}',cells[0]):continue
        name,repo=link(cells[1]);_,url=link(cells[2]);n=int(cells[0])
        extras.append(dict(session=n,module=(n-1)//4+1,name=name,repository=repo,url=url,observation=cells[3].split(' · HTTP')[0]))
    data=dict(source=source.name,source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),verified_on='2026-12-28',sessions=sessions,complements=extras)
    validate(data);catalogue.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
else:
    data=json.loads(catalogue.read_text(encoding='utf-8'));validate(data)
(ROOT/'dist/ateliers.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
(ROOT/'dist/ateliers.js').write_text('window.CHALLENGE_ATELIERS='+json.dumps(data,ensure_ascii=False)+';',encoding='utf-8')
print('Liens intégrés : 26 ateliers, 6 compléments, S27 principal non confirmé.')
