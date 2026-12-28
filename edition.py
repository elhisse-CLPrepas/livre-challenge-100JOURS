"""Publier l'édition web à partir des 35 fiches sources, sans modifier les originaux."""
from pathlib import Path
import json, hashlib
from PIL import Image
root=Path(__file__).resolve().parent
web=root/'dist'
import runpy
runpy.run_path(str(root/'integrer-liens.py'))
workshop_data=json.loads((root/'catalogue/ateliers.json').read_text(encoding='utf-8'))
rows=json.loads((root/'catalogue/affiches.json').read_text(encoding='utf-8'))
def content(key,text,goal):
    row=next(r for r in rows if r['id']==key)
    row.update(commentaire=text,production=goal)
m=rows[0]
assert m['id']=='M01'
m['archive']=m.copy()
png='assets/Module-01-LN-IA.png'
with Image.open(web/png) as im: dims=im.size
m.update(source='LN-IA · Affiche de synthèse du module 01, relance d’automne 2026',original='dist/'+png,image='assets/module-01.webp',png=png,dimensions=dims,sha256=hashlib.sha256((web/png).read_bytes()).hexdigest())
content('M01','Choisissez une tâche de votre quotidien. En quatre séances, vous allez préciser votre objectif, décider de ce que vous confiez à l’IA et vérifier un premier livrable.','Le prompt utilisé, le livrable corrigé, une preuve datée de votre vérification et votre engagement personnel.')
content('S01','Partez d’une difficulté que vous rencontrez dans votre activité. Décrivez le besoin et le résultat qui faciliterait votre travail.','Une fiche de départ : activité, besoin, difficulté et premier livrable envisagé.')
content('S02','Fixez un objectif que vous pourrez vérifier. Dans l’exemple fictif de Nadia, coach en organisation, le premier test consiste à construire une fiche de planning que ses clients peuvent remplir seuls.','Un objectif personnel, trois livrables classés par priorité et un indicateur de progression.')
content('S03','Dressez votre carte des usages. Par exemple, l’IA propose un planning, mais vous vérifiez sa durée, les contraintes et la place laissée aux imprévus.','Une carte qui associe chaque usage de l’IA à un risque, à un contrôle humain et à une preuve.')
content('S04','Appliquez une consigne à votre projet. Comparez le résultat à votre besoin initial. Indiquez ce que vous avez changé, pourquoi et comment vous avez vérifié la nouvelle version.','Un premier livrable corrigé, le prompt exécuté, une preuve datée et un engagement pour la suite.')
content('M05','Comprendre les fondations du web, préparer un pack mini-site et organiser sa vérification. Les ateliers relient les sources, le contenu, les fichiers produits et les preuves de contrôle. JSON et PWA sont abordés dans les supports techniques, avec des approfondissements facultatifs.','Repères HTML/CSS/JavaScript, pack mini-site, essais et page corrigée avec ses preuves.')
content('S18','Passer de ses sources à un pack mini-site. Le candidat précise son projet, prépare son contenu et sa consigne, puis teste le dossier produit. L’affiche rappelle les étapes techniques ; l’atelier d’automne les relie à des sources et à une preuve personnelle.','Pack mini-site, sources, consigne de production et compte rendu d’essai.')
content('S19','Explorer un fichier JSON local, observer les états de chargement et d’erreur, puis expliquer les résultats. La préparation PWA constitue une passerelle facultative : elle ne prouve pas à elle seule qu’une application installable a été livrée.','Fichier JSON, essais documentés et trace personnelle du laboratoire ; approfondissement PWA facultatif.')
for r in rows:
    if r['module']==5:
        r['note_editoriale']='Support visuel historique repris pour les ateliers d’automne 2026. Les dates éventuellement imprimées sur cette affiche appartiennent à son édition d’origine.'
(web/'catalogue.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
(web/'catalogue.js').write_text('window.CHALLENGE_CATALOGUE='+json.dumps(rows,ensure_ascii=False)+';',encoding='utf-8')

# Le livre intégral et ses exports utilisent exactement les textes du lecteur web.
from html import escape
(root/'catalogue/edition-web.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
parts=['# Le livre du Challenge 100 jours\n\nRelance d’automne 2026 · LN-IA\n\nPilotage : Prof. Abderrahman EL HISSE\n\n7 modules · 28 séances · 35 affiches commentées. Les commentaires sont une synthèse pédagogique des supports.\n']
nav=[];pages=[]
def workshop_html(r):
    if r['type']=='module':
        links=[w for w in workshop_data['sessions'] if w['module']==r['module'] and w['url']]
    else:
        links=[w for w in workshop_data['sessions'] if w['session']==r['numero'] and w['url']]
    extras=[w for w in workshop_data['complements'] if w['session']==r['numero']] if r['type']=='seance' else []
    anchors=[f'<a class="atelier-access" href="{escape(w["url"])}" target="_blank" rel="noopener noreferrer">Ouvrir l’atelier {w["session"]:02}</a>' for w in links]
    anchors += [f'<a class="atelier-access" href="{escape(w["url"])}" target="_blank" rel="noopener noreferrer">Complément S{w["session"]:02} · {escape(w["observation"])}</a>' for w in extras]
    pending='<p>Accès à l’atelier principal à confirmer.</p>' if r['type']=='seance' and r['numero']>=27 else ''
    return '<div class="atelier-links"><h3>Passer à la pratique</h3>'+''.join(anchors)+pending+'</div>'
for i,r in enumerate(rows,1):
    name=('Module' if r['type']=='module' else 'Séance')+f" {r['numero']:02}"
    note=r.get('note_editoriale','')
    parts.append(f"## {r['id']} · {r['titre']}\n\n![{name}](../dist/{r['image']})\n\n{r['commentaire']}\n\n**Production attendue :** {r['production']}\n"+(f"\n**Repère éditorial :** {note}\n" if note else '')+f"\nSource : `{r['source']}`\n")
    nav.append(f'<li class="{r["type"]}"><a href="#{r["id"]}">{escape(name)} · {escape(r["titre"])}</a></li>')
    archive=f'<p><a href="{r["archive"]["image"]}">Première affiche du Module 01 · collection d’origine</a></p>' if r.get('archive') else ''
    archive+=workshop_html(r)
    for w in workshop_data['sessions']+workshop_data['complements']:
        if r['type']=='seance' and w['session']==r['numero'] and w['url']:
            parts[-1]+=f"\n[Ouvrir la ressource S{r['numero']:02}]({w['url']})\n"
    pages.append(f'''<section id="{r['id']}" class="book-page"><p class="tag">{name} · Chapitre {r['module']} · Page {i}/35</p><h2>{escape(r['titre'])}</h2><div class="spread"><figure><a href="{r.get('png',r['image'])}"><img src="{r['image']}" alt="Affiche {escape(name)} : {escape(r['titre'])}" loading="lazy"></a></figure><article><p>{escape(r['commentaire'])}</p><h3>Production attendue</h3><p>{escape(r['production'])}</p>{('<p class="note">'+escape(note)+'</p>') if note else ''}{archive}<p class="source">Source : {escape(r['source'])}</p><a class="screen" href="index.html#{r['id']}">Ouvrir cette page dans le lecteur et le carnet</a></article></div><a class="screen" href="#sommaire">Retour au sommaire</a></section>''')
(root/'catalogue/livre-challenge-100jours-edition-web.md').write_text('\n'.join(parts),encoding='utf-8')
css='''*{box-sizing:border-box}html{scroll-padding-top:20px}body{margin:0;color:#0a2145;background:#edf2f8;font:18px/1.7 "Segoe UI",Arial,sans-serif}main{max-width:1200px;margin:auto;padding:35px 5%}a{color:#0a315e;text-underline-offset:4px}a:focus-visible,button:focus-visible{outline:3px solid #2687ec;outline-offset:4px}h1,h2{font-family:Georgia,serif;line-height:1.15;font-weight:500}h1{font-size:clamp(40px,6vw,68px)}h2{font-size:clamp(30px,4vw,42px)}.cover{background:#05142d;color:white;padding:8%;border-bottom:6px solid #e7bd6c}.cover a{color:#f7cd76}.tag{font-size:14px;letter-spacing:.07em;color:#85590f}.cover .tag{color:#f7cd76}.bar{display:flex;flex-wrap:wrap;align-items:center;gap:24px}.bar button{padding:13px 20px;background:#f7cd76;color:#0a2145;border:0;font:inherit;border-radius:5px;cursor:pointer}#sommaire{padding:35px 4%;background:white}ol{list-style:none;padding:0}li{margin:8px 0}li.module{font-weight:700;margin-top:25px}li.seance{padding-left:25px}.book-page{padding:40px 4%;margin-top:25px;background:white;border:1px solid #d7dfe9}.spread{display:grid;grid-template-columns:1fr 1fr;gap:35px;align-items:start}figure{margin:0}figure img{width:100%;max-height:820px;object-fit:contain}article p{margin-top:0}.source{font-size:14px;color:#485a71;overflow-wrap:anywhere;margin-top:30px}.note{font-size:16px;background:#fff6df;border-left:3px solid #b5822b;padding:14px}h3{font-size:19px;margin-top:30px}footer{padding:40px 0;color:#485a71;font-size:16px}@media(max-width:700px){.spread{grid-template-columns:1fr}.book-page{padding:24px 6%}main{padding:15px 3%}}@media print{@page{size:A4;margin:12mm}body{background:white;font:11pt/1.45 "Segoe UI",Arial,sans-serif}main{max-width:none;padding:0}.screen{display:none!important}.cover{color:#0a2145;background:white;break-after:page;padding:20mm 0}.cover .tag{color:#85590f}#sommaire{break-after:page;columns:2;font-size:9pt}#sommaire h2{column-span:all}.book-page{break-before:page;break-inside:avoid;border:0;margin:0;padding:0}h2{font-size:22pt;margin:6mm 0}.spread{grid-template-columns:1.05fr 1fr;gap:7mm}figure img{max-height:210mm}.source{font-size:8pt}.note{font-size:9pt}.tag{font-size:9pt}h3{font-size:12pt;margin-top:6mm}a{color:inherit;text-decoration:none}footer{break-before:page}}'''
css+='\n.atelier-access{display:block;margin:12px 0;padding:12px 14px;border:1px solid #c49a4a;border-radius:7px;background:linear-gradient(145deg,#fff2c2,#eac06a);color:#102b4c;font-weight:600;text-decoration:none;box-shadow:0 4px 0 #9a712b}.atelier-links{margin-top:24px}@media print{.atelier-access{background:white;box-shadow:none;font-size:9pt;padding:5px}.atelier-access:after{content:" (" attr(href) ")";font-weight:400;overflow-wrap:anywhere}}'
(web/'livre-integral.css').write_text(css,encoding='utf-8')
(web/'livre-integral.html').write_text('''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Le livre intégral · Challenge 100 jours · LN-IA</title><link rel="stylesheet" href="livre-integral.css"></head><body><main><header class="cover"><p class="tag">LN-IA · RELANCE D’AUTOMNE 2026</p><h1>Le livre du Challenge<br>100 jours</h1><p>7 modules · 28 séances · 35 affiches commentées</p><p>Prof. Abderrahman EL HISSE<br>Laboratoire Numérique IA</p><p>Une lecture continue des affiches sélectionnées pour les ateliers, avec leur commentaire et leur production attendue.</p><div class="bar screen"><a href="index.html">Revenir au lecteur interactif</a><button id="print-book" hidden>Imprimer ou enregistrer en PDF</button></div><p class="screen">Le livre se lit sans JavaScript. Pour l’impression, utilisez aussi la commande Imprimer de votre navigateur.</p></header><nav id="sommaire" aria-label="Sommaire du livre intégral"><h2>Sommaire</h2><ol>'''+''.join(nav)+'''</ol></nav>'''+''.join(pages)+'''<footer><p>Les commentaires sont une synthèse des supports. Certains visuels historiques conservent leur date d’origine. La présentation du programme ne constate pas la réalisation des séances ni la validation individuelle des participants.</p></footer></main><script src="livre-integral.js"></script></body></html>''',encoding='utf-8')
(web/'livre-integral.js').write_text("const printButton=document.getElementById('print-book');printButton.hidden=false;printButton.addEventListener('click',()=>window.print());",encoding='utf-8')
print('Édition web et livre intégral synchronisés : 35 pages, 28 séances.')
