from pathlib import Path
import json, shutil, hashlib, csv, re, html
from PIL import Image, ImageOps, ImageDraw

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
DIST=HERE/'dist'
DIST.mkdir(exist_ok=True)

modules=[
('Cadrage et prise de conscience','Entrer dans le challenge avec un objectif personnel et une méthode de production. Ce premier module relie les usages de l’IA à des besoins concrets et installe la responsabilité du candidat.','Fiche de départ, objectif personnel, carte des usages et engagement.'),
('Prompts et dialogue avec l’IA','Apprendre à piloter la réponse de l’IA en précisant le contexte, la mission, les contraintes et le format. Le parcours conduit du prompt simple à une consigne personnelle réutilisable, puis au contrôle de la réponse.','Prompts simple, structuré et maître personnel, avec grille de contrôle.'),
('Documents professionnels','Transformer une idée en dossier exploitable : cadrer, définir le projet, organiser un guide et produire une version corrigée. L’affiche ouvre une progression où la qualité du document dépend aussi de la relecture humaine.','Note de cadrage, fiche projet, plan et guide professionnel V1 puis V2.'),
('Communication assistée','Passer du guide professionnel au message destiné à un public précis. La version d’automne articule formulation humaine, variantes assistées, vérification d’une règle et exécution d’un notebook avant correction du message.','Messages comparés, données justifiées, notebook et message corrigé.'),
('Pages web simples et présence numérique','Organiser une présence numérique lisible à partir de contenus déjà contrôlés. Du plan à la page corrigée, chaque séance apporte une pièce qui aide un lecteur à comprendre le projet et à agir.','Structure, contenu, page V1 et page V2.'),
('Organisation, workflows et atelier numérique','Faire durer les productions grâce à une organisation claire, un atelier VS Code / Codex, le suivi des versions et une documentation compréhensible. La méthode doit permettre à un tiers de retrouver et rouvrir les pièces.','Arborescence, description de l’atelier, workflow et README.'),
('Portfolio final et validation','Rendre la progression démontrable en sélectionnant des preuves, en construisant un parcours de lecture et en préparant une présentation. La validation finale repose sur les pièces examinées et la décision du pilote.','Sélection argumentée, portfolio, pitch et dossier final.')]

sessions=[
('Lancement du Challenge','Comprendre le cadre de l’atelier et passer de la curiosité à une première intention de production. L’affiche d’ouverture sert de repère pour démarrer le parcours.','Fiche de départ du candidat.'),
('Objectif personnel et autonomie numérique','Relier un besoin personnel à des productions concrètes. Cette étape donne une direction au challenge et invite à définir ce que le candidat veut savoir produire, vérifier et retrouver.','Objectif personnel et trois livrables visés.'),
('IA et production moderne','Distinguer une réponse générée d’un travail organisé. La séance place le contrôle humain au centre et aide à repérer des usages utiles de l’IA pour son projet.','Carte personnelle des usages de l’IA.'),
('Produire, contrôler, s’engager','Consolider le cadre de participation et l’engagement du candidat. L’affiche relie la production à sa vérification : chacun conserve des traces de son travail et assume ses choix.','Engagement candidat et premières preuves classées.'),
('Bases du prompt','Transformer une demande vague en consigne utile. L’affiche présente l’entrée dans le dialogue avec l’IA : expliciter une intention avant de demander une production.','Prompt simple V1.'),
('Prompt structuré','Organiser le rôle, le contexte, la mission, les contraintes et le format de sortie. Le candidat compare les résultats pour comprendre comment la précision de la demande guide la réponse.','Prompt structuré et comparaison des réponses.'),
('Prompt maître personnel','Construire une consigne réutilisable à partir de son profil, de ses objectifs et de ses livrables. Le prompt personnel devient un outil de travail que l’on ajuste après usage.','Prompt maître personnel V1.'),
('Contrôle et validation des réponses','Relire la réponse avec des critères explicites : exactitude, clarté, utilité et cohérence. L’affiche clôt le module en rappelant que la sortie de l’IA doit être corrigée avant d’être retenue.','Grille de contrôle et réponse corrigée.'),
('Note de cadrage','Donner à un document une intention, un destinataire et un périmètre. La note courte prépare les choix du dossier professionnel avant la rédaction détaillée.','Note de cadrage courte.'),
('Fiche projet V1','Passer de l’idée à un projet formulé : problème, public, promesse, livrables et étapes. Cette fiche sert de point de référence pour les productions suivantes.','Fiche projet V1.'),
('Plan du guide pratique','Organiser les informations pour un lecteur précis. Le plan rend visible la progression du guide et permet de vérifier sa cohérence avant la rédaction.','Plan de guide pratique.'),
('Guide professionnel V1 puis V2','Assembler le guide, relire une première version et apporter une correction réelle. Le journal des modifications explique comment le document a été amélioré.','Guide V1, guide V2 et journal des corrections.'),
('Du guide au message','Extraire un fait sourcé du guide et l’adapter à un public et à une action. L’affiche ouvre la communication assistée à partir d’une matière déjà documentée.','Message court relié à sa source.'),
('Un message, trois variantes','Comparer une version humaine et plusieurs formulations. La manipulation aide à choisir un ton et une structure adaptés au canal, en gardant le sens du message.','Versions comparées et choix argumenté.'),
('Vérifier une règle','Prédire un résultat, essayer une règle et observer ses limites. Le candidat justifie les champs de ses données avant de les transmettre à l’étape de production.','Essais documentés et données justifiées pour S16.'),
('Du notebook au message corrigé','Exécuter le notebook, comparer les brouillons et décider d’une correction humaine. Le message exporté est rouvert pour vérifier que la modification est réellement conservée.','Notebook, message corrigé et preuve S16.'),
('Structure d’une page simple','Mettre en ordre les sections d’une page à partir du travail de communication. Le plan doit permettre au lecteur de repérer le public, le bénéfice et l’action attendue.','Structure de page et ordre des sections justifié.'),
('Contenu web','Rédiger les blocs du site avec une promesse claire et un appel à l’action. Le commentaire invite à relier les affirmations au guide et à expliquer une correction.','Contenu de page et correction expliquée.'),
('Page simple V1','Assembler une première page utilisable et vérifier son ouverture depuis une copie déplacée. Cette étape transforme le contenu en ressource numérique que l’on peut parcourir.','Page V1 et résultat du test d’ouverture.'),
('Correction de page','Observer la lecture par un tiers, corriger la page et conserver les deux versions. La séance clôt le module par une V2 plus lisible et un index de ses preuves.','Page V2, retour lecteur et index des preuves M05.'),
('Organisation numérique','Classer les productions dans une arborescence explicite et utiliser des noms de fichiers compréhensibles. La réussite se constate lorsqu’un tiers retrouve et ouvre la bonne version.','Arborescence et chemin de fichier rouvert.'),
('Atelier VS Code / Codex','Installer un cadre de travail où les demandes restent ciblées et les modifications sont relues. Le candidat montre le fichier travaillé et explique la différence retenue.','Description de l’atelier et modification expliquée.'),
('Workflow simple','Décrire une suite de gestes reproductibles avec un point de contrôle et un retour possible à la correction. Les essais distinguent un cas fidèle d’un cas non sourcé.','Workflow personnel et deux essais documentés.'),
('Documentation du projet','Rédiger un README qui permet à une autre personne de retrouver la page et d’effectuer le premier geste. Le document prépare la sélection des preuves du portfolio.','README testé par un tiers et bilan M06.'),
('Sélection des preuves','Choisir les pièces qui montrent une compétence et une progression. Chaque choix est argumenté et accompagné du chemin permettant de retrouver le travail.','Sélection des preuves avec compétence et avant/après.'),
('Assemblage du portfolio','Construire un parcours de lecture depuis un index jusqu’aux pièces et à leurs corrections. Le lecteur doit pouvoir vérifier la progression sans dépendre d’une explication orale.','Portfolio V1 et parcours de lecture testé.'),
('Pitch de progression','Présenter brièvement son parcours en ouvrant une preuve au bon moment. La séance relie le discours à une compétence observable et à un retour d’auditeur.','Pitch rédigé, durée mesurée et retour d’auditeur.'),
('Soutenance et validation finale','Rouvrir les pièces, expliquer ses choix et soumettre le portfolio à l’examen du pilote. L’affiche annonce la clôture ; elle ne constitue pas une validation individuelle des participants.','Portfolio final, grille datée et décision du pilote.')]

sources={
'M01':'Affiche challenge 100 jours partie 2 - Module 01-Mme-Valérie.png',
'S01':'ATELIERS-MODULE-01/Atelier-séance-01_25_SEPTEMBRE_2026/affiches-seance01/visuel-01-ouverture-seance-01-v3.png',
'S02':'ATELIERS-MODULE-01/Atelier-séance-02_28_SEPTEMBRE_2026/Affiche-présentation-séance-02-module01.png',
'S03':'ATELIERS-MODULE-01/Atelier-séance-03_02_OCTOBRE_2026/atelier-seance-03-02-OCTOBRE-2026/Séance 03 _ IA et production moderne.png',
'S04':'ATELIERS-MODULE-01/Atelier-séance-04_05_OCTOBRE_2026/atelier-seance-04-LN-IA/Atelier LN-IA _ produire, contrôler, s’engager.png',
}
b='ATELIERS-MODULE-02/atelier-seance-08-ln-in/public/assets/affiches/'
for k,v in {'M02':'module-02-vue-ensemble.webp','S05':'seance-05-bases-prompt.webp','S06':'seance-06-prompt-structure.webp','S07':'seance-07-prompt-maitre.webp','S08':'seance-08-controle-validation.webp'}.items(): sources[k]=b+v
b='ATELIERS-MODULE-03/atelier-seance-12-ln-ia/affiches/'
for k,v in {'M03':'Dossier professionnel — Module 03.png','S09':'Note de cadrage _ les 6 éléments essentiels.png','S10':'Atelier LN-IA _ Fiche projet V1.png','S11':'Plan du Guide Pratique — Séance 11.png','S12':'Séance 12 _ Guide du projet professionnel.png'}.items(): sources[k]=b+v
b='ATELIERS-MODULE-04/Affiches-module04/'
for k,v in {'M04':'Module 04 · Communication assistée · Automne 2026.png','S13':'Séance 13 _ du guide au message.png','S14':'Séance 14 _ un message, trois variantes.png','S15':'Séance 15 _ vérifier une règle.png','S16':'Séance 16_Du notebook au message corrigé.png'}.items(): sources[k]=b+v
for n in range(17,29): sources[f'S{n:02}']=f'Sources-LN-IA-S17-S28/seances/S{n:02}/site/supports/affiche-seance.png'
for m,n in [(5,17),(6,21),(7,25)]: sources[f'M{m:02}']=f'Sources-LN-IA-S17-S28/seances/S{n:02}/site/supports/affiche-module.png'
b='ATELIERS-MODULE-05/01-MODULE-05/04-AFFICHES/'
for k,v in {'M05':'Affiche-présentation-MODULE05.png','S17':'Affiche-présentation-séance-17.png','S18':'Affiche-presentation-séance-18.png','S19':'Affiche-presentation-séance-19.png','S20':'Affiche-01-presentation-séance-20.png'}.items(): sources[k]=b+v
b='ATELIERS-MODULE-06/AFFICHES/LN-IA-DESIGN-V2/'
sources['M06']=b+'01-module-06-ln-ia-design-v2.png'
for i,n in enumerate(range(21,25),2): sources[f'S{n}']=b+f'{i:02}-seance-{n}-ln-ia-design-v2.png'
b='ATELIERS-MODULE-07/MODULE-07-Challenge-Automne/Affiches-M07/'
for k,v in {'M07':'Affiche-présentation-module-O7.png','S25':'Affiche-presentation-seance-25-MODULE07.png','S26':'Affiche-presentation-seance-26-Module07.png','S27':'affiche-presentation-seance-27-pitch-portfolio-ln-ia.png','S28':'Affiche-finale-28-decembre-2026-quatre-finalistes.png'}.items(): sources[k]=b+v

# Ajustements aux affiches détaillées retenues pour le module 5.
sessions[16]=('Comprendre les fondations du web','Repérer le rôle du HTML, du CSS et du JavaScript et observer la structure d’une page. L’affiche ouvre le module web en reliant les notions à une première trace de compréhension.','Preuve de compréhension des fondations du web.')
sessions[17]=('Manipuler : produire le mini-site V1','Passer de l’observation à la manipulation en assemblant les éléments du mini-site. La séance relie prompt, fichiers HTML/CSS/JavaScript, test et correction.','Mini-site V1 testé et première preuve conservée.')
sessions[18]=('JSON local et préparation PWA','Structurer des données locales et préparer une application web progressive. Le candidat examine le rôle du JSON, du stockage et des éléments de la PWA avant de retenir une version.','Données locales, préparation PWA et traces de contrôle.')
sessions[19]=('Produire, contrôler et prouver','Finaliser un projet testable et documenter les vérifications. L’affiche clôt le module en reliant la production à un README, au contrôle et à une preuve de fonctionnement.','Projet testé, correction documentée et preuve M05.')
oldpath=HERE/'catalogue/affiches.json'
old={r['id']:r for r in json.loads(oldpath.read_text(encoding='utf-8'))} if oldpath.exists() else {}

records=[]
for m in range(1,8):
    for key,kind,num,tup in [(f'M{m:02}','module',m,modules[m-1])]+[(f'S{n:02}','seance',n,sessions[n-1]) for n in range(m*4-3,m*4+1)]:
        source=ROOT/sources[key]
        if not source.is_file(): raise FileNotFoundError(source)
        folder=HERE/'affiches'/('01-modules' if kind=='module' else '02-seances')
        folder.mkdir(parents=True,exist_ok=True)
        dest=folder/(key.lower()+source.suffix)
        shutil.copy2(source,dest)
        web=DIST/'assets'/'affiches'/f'{key.lower()}.webp'
        web.parent.mkdir(parents=True,exist_ok=True)
        with Image.open(source) as im:
            dims=im.size
            if not web.exists() or old.get(key,{}).get('sha256')!=hashlib.sha256(source.read_bytes()).hexdigest():
                im=im.convert('RGB'); im.thumbnail((1600,1800)); im.save(web,'WEBP',quality=88)
        records.append(dict(id=key,type=kind,numero=num,module=m,titre=tup[0],commentaire=tup[1],production=tup[2],source=sources[key],original=dest.relative_to(HERE).as_posix(),image=web.relative_to(DIST).as_posix(),sha256=hashlib.sha256(source.read_bytes()).hexdigest(),dimensions=dims))

catalog=HERE/'catalogue';catalog.mkdir(exist_ok=True)
(catalog/'affiches.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
with (catalog/'provenance.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['id','titre','source','original','sha256']);w.writeheader();w.writerows({k:r[k] for k in w.fieldnames} for r in records)
(DIST/'catalogue.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
(DIST/'catalogue.js').write_text('window.CHALLENGE_CATALOGUE='+json.dumps(records,ensure_ascii=False)+';',encoding='utf-8')
shutil.copy2(ROOT/'logo-LN-IA.png',DIST/'assets'/'logo-ln-ia.png')
chapters=['# Le livre du Challenge 100 jours\n\n## Relance de l’automne · LN-IA\n\nÉdition de présentation du 21 décembre 2026. Les commentaires sont une synthèse éditoriale des supports ; ils ne constituent pas une transcription des affiches.\n']
for r in records:
    chapters.append(f"## {r['id']} · {r['titre']}\n\n![{r['titre']}](../{r['original']})\n\n{r['commentaire']}\n\n**Production attendue :** {r['production']}\n\nSource : `{r['source']}`\n")
(catalog/'livre-challenge-100jours.md').write_text('\n'.join(chapters),encoding='utf-8')

# Planche de contrôle : les sources restent intactes.
sheet=Image.new('RGB',(1200,7*270),'#eeeeee');draw=ImageDraw.Draw(sheet)
for i,r in enumerate(records):
    with Image.open(ROOT/r['source']) as im:
        im=ImageOps.contain(im.convert('RGB'),(230,240))
        x=(i%5)*240;y=(i//5)*270;sheet.paste(im,(x+(230-im.width)//2,y));draw.text((x+8,y+243),r['id'],fill='black')
(HERE/'verification').mkdir(exist_ok=True)
sheet.save(HERE/'verification'/'planche-35-affiches.jpg')
print(f'{len(records)} affiches collectées ; 7 modules ; 28 séances. Sources originales préservées.')

# Conserver l’ouverture révisée du premier module et le crédit de la première édition.
import runpy
runpy.run_path(str(HERE/"edition.py"))
