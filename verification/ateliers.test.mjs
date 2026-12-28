import {Window} from 'happy-dom';
import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
const root=new URL('../',import.meta.url);
const text=p=>readFileSync(new URL(p,root),'utf8');
const w=new Window({url:'https://livre.example/livre-challenge-100JOURS/',settings:{enableJavaScriptEvaluation:true,disableJavaScriptFileLoading:true,disableCSSFileLoading:true,enableImageFileLoading:false}});
w.Option=function(text,value){const o=w.document.createElement('option');o.text=text;o.value=String(value);return o};
const $=id=>w.document.getElementById(id);
const check=(yes,msg)=>{if(!yes)throw new Error(msg)};
function change(id,value){$(id).value=value;$(id).dispatchEvent(new w.Event(id.includes('search')?'input':'change',{bubbles:true}))}
function page(id){w.location.hash=id;w.dispatchEvent(new w.HashChangeEvent('hashchange'))}
try{
  w.document.write(text('dist/index.html'));
  w.eval(text('dist/catalogue.js'));w.eval(text('dist/ateliers.js'));w.eval(text('dist/app.js'));
  const data=w.CHALLENGE_CATALOGUE,work=w.CHALLENGE_ATELIERS;
  check($('workshop-cards').children.length===33,'33 ressources dans le répertoire');
  check($('workshop-cards').querySelectorAll('.gold-link').length===32,'32 accès publics confirmés');
  for(const r of data){
    page(r.id);check($('title').textContent===r.titre,'Page '+r.id);
    const links=[...$('atelier-context').querySelectorAll('a[href^="https://"]')];
    const expected=(r.type==='module'?work.sessions.filter(x=>x.module===r.module):work.sessions.filter(x=>x.session===r.numero)).filter(x=>x.url);
    for(const e of expected)check(links.some(a=>a.href===e.url),'Atelier ciblé '+r.id);
    for(const a of links)check(a.target==='_blank'&&a.rel.includes('noopener'),'Nouvel onglet sécurisé');
    if(r.type==='seance'){
      for(const e of work.complements.filter(x=>x.session===r.numero))check(links.some(a=>a.href===e.url),'Complément '+r.id);
      const wrong=work.sessions.filter(x=>x.session!==r.numero&&x.url).map(x=>x.url);
      check(!links.some(a=>wrong.includes(a.href)),'Pas de lien vers un autre atelier');
    }
  }
  page('S27');check($('atelier-context').querySelector('.pending-notice'),'S27 principal non confirmé');
  check($('atelier-context').querySelector('a.gold-link').href.includes('/demonstration-pitch-s27-ln-ia/'),'Démo S27');
  page('S28');check($('atelier-context').querySelectorAll('.gold-link').length===0,'Pas de finale historique proposée comme accès automne');
  change('workshop-type','extra');check($('workshop-cards').children.length===6,'Filtre compléments');
  change('workshop-module','7');check($('workshop-cards').children.length===3,'Trois compléments M07');
  change('workshop-search','S27');check($('workshop-cards').children.length===1,'Recherche ciblée S27');
  $('workshop-reset').click();check($('workshop-cards').children.length===33,'Réinitialisation');
  const bad='https://elhisse-clprepas.github.io/atelier-seance-27-ln-ia/';
  check(![...w.document.querySelectorAll('a[href]')].some(a=>a.href===bad),'Pas de bouton actif vers le 404 S27');
  const report='# Vérification des liens et du parcours pratique\n\nEssais réussis sur le fichier construit par Vite : 35 pages, 26 ateliers principaux, 6 compléments, correspondance de chaque lien avec sa séance, ouverture dans un nouvel onglet, états S27/S28, filtres et recherche du répertoire.\n\nLes essais DOM ne constituent pas une vérification du rendu visuel. Les adresses reprises sont celles contrôlées dans l’inventaire du 28 décembre 2026.\n';
  writeFileSync(new URL('verification/ateliers.md',root),report);
  console.log('Parcours pratique vérifié : 26 ateliers, 6 compléments, 35 pages.');
}finally{await w.happyDOM.close()}
