// Test DOM sans navigateur : fournir le chemin d’une installation existante de happy-dom.
import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,dirname} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const {Window}=process.argv[2]?await import(pathToFileURL(resolve(process.argv[2])).href):await import('happy-dom');
const win=new Window({url:'https://livre.example/',settings:{enableJavaScriptEvaluation:true,disableJavaScriptFileLoading:true,disableCSSFileLoading:true,enableImageFileLoading:false}});
// Constructeur navigateur absent de cette version du simulateur.
win.Option=function(text,value){const option=win.document.createElement('option');option.text=text;option.value=String(value);return option};
const html=readFileSync(resolve(root,'dist/index.html'),'utf8');
win.document.write(html);
const code=readFileSync(resolve(root,'dist/catalogue.js'),'utf8')+'\n'+readFileSync(resolve(root,'dist/ateliers.js'),'utf8')+'\n'+readFileSync(resolve(root,'src/app.js'),'utf8').replace(/^import '\.\/style\.css';\r?\n/,'');
const checks=`
function check(condition,message){if(!condition)throw new Error(message)}
for(let i=0;i<data.length;i++){
  render(i);
  check(el('title').textContent===data[i].titre,'Titre '+data[i].id);
  check(el('poster').getAttribute('src')===data[i].image,'Image '+data[i].id);
}
render(0);check(el('prev').disabled&&el('previous').disabled,'Début du livre');
render(34);check(el('next').disabled,'Fin du livre');
el('kind').value='seance';el('filter').value='';el('search').value='';gallery();
check(el('tiles').querySelectorAll('a').length===28,'28 séances');
el('kind').value='module';gallery();check(el('tiles').querySelectorAll('a').length===7,'7 modules');
el('kind').value='';gallery();check(el('tiles').querySelectorAll('a').length===35,'35 affiches');
el('kind').value='seance';el('filter').value='4';gallery();check(el('tiles').querySelectorAll('a').length===4,'Séances du module 4');
el('search').value='regle';gallery();check(el('tiles').querySelectorAll('a').length===1,'Recherche sans accent');
el('search').value='introuvablezz';gallery();check(el('tiles').querySelectorAll('a').length===0,'Aucun résultat');
el('clear-filters').click();check(el('tiles').querySelectorAll('a').length===28,'Réinitialisation');
render(idx('S19'));check(!el('editorial-note').hidden,'Note historique M05');
render(idx('S26'));check(el('editorial-note').hidden,'Note absente hors M05');
el('which').value='7';showFields('S26');el('field-S26').value='Essai conservé';el('field-S26').dispatchEvent(new Event('input',{bubbles:true}));
check(JSON.parse(localStorage.getItem(noteKey)).S26==='Essai conservé','Sauvegarde du carnet');
showFields('S26');check(el('field-S26').value==='Essai conservé','Réouverture du carnet');
remember('S26');check(el('start').getAttribute('href')==='#S26','Reprise de lecture');
el('zoom').click();check(el('lightbox').open,'Agrandissement');el('lightbox').close();
window.__testsPassed=true;
`;
try{
  win.eval(code+'\n'+checks);
  if(!win.__testsPassed)throw new Error('Tests non exécutés');
  const report='# Essais du lecteur sur DOM simulé\n\nRéussis : 35 pages et images, limites de navigation, filtres 28 séances / 7 modules / 35 affiches, filtre de module, recherche sans accent, résultat vide et réinitialisation, notes historiques, sauvegarde et réouverture du carnet, reprise de lecture, ouverture de l’agrandissement.\n\nCes essais utilisent happy-dom, sans chargement réseau. Ils ne mesurent pas le rendu visuel ni l’impression réelle.\n';
  writeFileSync(resolve(root,'verification/lecteur.md'),report);
  console.log('Tests DOM du lecteur réussis.');
}finally{await win.happyDOM.close()}
