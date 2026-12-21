'use strict';
const data = window.CHALLENGE_CATALOGUE;
const el = id => document.getElementById(id);
const all = selector => Array.from(document.querySelectorAll(selector));
const pad = n => String(n).padStart(2,'0');
const modId = n => 'M' + pad(n);
const modules = data.filter(r => r.type === 'module');
const sessions = m => data.filter(r => r.module === m && r.type === 'seance');
const idx = id => data.findIndex(r => r.id === id);
const label = r => (r.type === 'module' ? 'Module ' : 'Séance ') + pad(r.numero);
const esc = s => String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const prompts = [
'Quelle tâche vous prend du temps ? Décrivez votre activité, la difficulté et la personne qui utilisera votre première production.',
'Complétez « Je veux savoir produire… pour… ». Nommez trois livrables et choisissez celui que vous testerez en premier.',
'Choisissez une tâche à confier à l’IA. Quel risque voyez-vous ? Indiquez la source ou le test qui vous permettra de vérifier sa réponse.',
'Gardez votre brouillon. Comparez un passage à vos données, corrigez-le puis rouvrez le fichier. Qu’avez-vous vérifié ?',
'Rédigez une consigne en une phrase. Comparez la réponse au résultat que vous aviez en tête.',
'Reprenez le même besoin en précisant rôle, contexte, mission, contraintes et format. Quelle différence observez-vous ?',
'Remplacez le sujet et le public par des champs à compléter. Testez votre prompt sur un deuxième cas.',
'Contrôlez un fait à sa source et repérez une formulation ambiguë. Conservez la réponse initiale et votre correction.',
'Indiquez le destinataire, la décision à prendre et ce qui restera hors du document.',
'Expliquez le problème et le résultat attendu. Quelle étape permettra à votre lecteur de constater le progrès ?',
'Placez les rubriques dans l’ordre où le lecteur en aura besoin. Demandez à un collègue de trouver la première action.',
'Montrez un extrait avant et après correction. Quelle erreur ou ambiguïté avez-vous éliminée ?',
'Reprenez une information de votre guide. À quel lecteur vous adressez-vous et quelle action attendez-vous de lui ?',
'Comparez les trois messages au texte de départ. Lequel conserve le mieux le sens et convient au canal choisi ?',
'Écrivez le résultat que vous prévoyez avant le test. Notez le résultat observé et expliquez tout écart.',
'Rouvrez le message exporté. Retrouvez la correction retenue et expliquez comment vous en avez vérifié le sens.',
'Sur une même page, repérez un élément du contenu, un choix de style et une interaction.',
'Testez une action dans votre mini-site. Conservez la version du fichier et une capture du résultat.',
'Modifiez un seul champ du fichier JSON. Quel changement voyez-vous après avoir rechargé la page ?',
'Reproduisez le défaut de la V1 puis refaites le test sur la V2. Conservez les deux observations.',
'Fermez votre dossier puis retrouvez le livrable sans utiliser les fichiers récents. Notez son chemin.',
'Demandez une modification limitée à Codex et relisez la différence. Quel changement acceptez-vous et pourquoi ?',
'Rejouez les mêmes étapes sur deux entrées. Quand faut-il interrompre la production pour vérifier une source ?',
'Confiez le README à une autre personne. Où a-t-elle hésité ? Réécrivez cette étape et refaites le test.',
'Pour chaque preuve retenue, nommez la compétence et montrez ce qui a changé entre les deux versions.',
'Partez de l’index du portfolio et ouvrez chaque pièce. Réparez les liens qui ne fonctionnent pas.',
'Chronométrez votre présentation. À quel moment montrez-vous la preuve qui appuie votre propos ?',
'Rouvrez vos pièces pendant la soutenance. Consignez le retour du pilote et sa décision seulement après réception.'
];
let current = 0;
let lastPage = null;
let storageOK = true;
function readLocal(key) { try {return localStorage.getItem(key)} catch {storageOK=false;return null} }
function writeLocal(key,value) { try {localStorage.setItem(key,value);return true} catch {return false} }
function remember(id) {
  lastPage = id;
  writeLocal('lnia-livre-page',id);
  updateStart();
}
function updateStart() {
  const r = data[idx(lastPage)];
  if(!r || r.id==='M01') {
    el('start').href = '#M01';
    el('start').querySelector('span').textContent='Lire le module 01';
  } else {
    el('start').href = '#'+r.id;
    el('start').querySelector('span').textContent='Reprendre · '+r.id;
  }
}
lastPage = readLocal('lnia-livre-page');
updateStart();
el('modules').innerHTML = modules.map(m => `<a class="module" href="#${m.id}"><b>${pad(m.numero)}</b><span>${esc(m.titre)}<small>Séances ${pad(m.numero*4-3)} à ${pad(m.numero*4)}</small></span></a>`).join('');
for(const m of modules) {
  el('filter').add(new Option(label(m),m.numero));
  el('which').add(new Option(label(m)+' · '+m.titre,m.numero));
}
const atelier='<a href="https://elhisse-clprepas.github.io/atelier-seance-04-LN-IA-pratique/" target="_blank" rel="noopener">Ouvrir l’atelier pratique de la séance 04</a>';
const introPractice = `<h3>Du besoin au premier livrable vérifié</h3>
<p>Dans le cas fictif « Cap sur ma semaine », Nadia prépare un guide, une page de présentation et un rapport. Pour son premier essai, elle choisit une seule fiche de planning. Le brouillon prévoit sept priorités et aucune marge. Nadia en retient trois et réserve 45 minutes aux imprévus.</p>
<p><strong>À votre tour :</strong> choisissez une page de votre projet. Voici une consigne à adapter dans votre assistant IA.</p>
<blockquote id="sample">Prépare une fiche d’une page pour [public] à partir de [mes données]. Elle doit permettre de [action]. Utilise uniquement les informations fournies. Signale les éléments à confirmer. Termine par trois points que je peux vérifier.</blockquote>
<button class="btn secondary" id="copy-prompt"><svg><use href="#i-copy"/></svg>Copier le prompt</button>
<p>Rédigez ou corrigez le document dans votre outil habituel. Enregistrez la nouvelle version et rouvrez-la pour contrôler votre modification.</p>
<h3>Les quatre pièces du portfolio</h3>
<ol><li>Le prompt que vous avez réellement utilisé.</li><li>Le livrable corrigé avec une justification de votre choix.</li><li>Une preuve datée du contrôle, par exemple une capture du fichier rouvert.</li><li>Votre engagement personnel avec une prochaine action et sa date.</li></ol>${atelier}`;
function render(i) {
  current = i;
  const r = data[i], mod = r.type==='module';
  el('chapter').textContent = mod ? label(r) : 'Module '+pad(r.module)+' · '+r.id;
  el('title').textContent = r.titre;
  el('description').textContent = r.commentaire;
  el('editorial-note').textContent = r.note_editoriale || '';
  el('editorial-note').hidden = !r.note_editoriale;
  el('production').textContent = r.production;
  el('goal-title').textContent= mod ? 'À réunir dans votre portfolio' : 'Votre production';
  el('poster').src=r.image;
  el('poster').alt=label(r)+' : '+r.titre;
  el('download').href=r.png || r.image;
  el('download').download=r.png?'Module-01-LN-IA.png':'LN-IA-'+r.id+'.webp';
  el('download').textContent=r.png?'Télécharger le PNG':'Télécharger l’affiche';
  el('source').textContent='Source : '+r.source;
  if(r.archive){
    const link=document.createElement('a');
    link.href=r.archive.image; link.target='_blank';link.rel='noopener';
    link.textContent='Consulter la première affiche de Mme Valérie';
    el('source').append(document.createElement('br'),link);
  }
  el('about').open=false;
  el('notes-caption').textContent=mod?'Préparer mon portfolio':'Noter mon essai';
  el('position').textContent=(i+1)+' / '+data.length;
  el('prev').disabled=el('previous').disabled=i===0;
  el('next').disabled=i===data.length-1;
  el('forward').textContent = data[i+1] ? label(data[i+1])+' · '+data[i+1].titre : 'Retour au sommaire';
  el('session-links').innerHTML=mod?
    '<h3>Les quatre séances</h3>'+sessions(r.module).map(s=>`<a href="#${s.id}"><b>${s.id}</b>${esc(s.titre)}</a>`).join(''):
    `<a href="#${modId(r.module)}">Revoir le module ${pad(r.module)}</a>`;
  el('exercise').innerHTML=mod?'':'<h3>À vous de pratiquer</h3><p>'+esc(prompts[r.numero-1])+'</p>';
  el('practice').innerHTML=r.id==='M01'?introPractice:r.id==='S04'?'<h3>Rejouer la démonstration</h3><p>Repérez une correction dans la fiche de Nadia, puis reproduisez la démarche sur votre projet. Rassemblez le prompt, la version corrigée, une preuve datée et votre engagement.</p>'+atelier:'';
  if(el('copy-prompt')) el('copy-prompt').onclick=e=>copy(el('sample').textContent,e.currentTarget,'Prompt copié');
  all('.module').forEach((a,k)=>{
    a.classList.toggle('active',k+1===r.module);
    if(k+1===r.module)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');
  });
  document.title=label(r)+' · '+r.titre+' | Challenge 100 jours · LN-IA';
}
function toggleIndex(open) {
  el('sommaire').classList.toggle('open',open);
  el('toggle-index').setAttribute('aria-expanded',open);
  el('toggle-index').textContent=open?'Masquer':'Afficher les 7 modules';
}
el('toggle-index').onclick=()=>toggleIndex(!el('sommaire').classList.contains('open'));
function menu(open){
  el('nav').classList.toggle('open',open);
  el('menu').setAttribute('aria-expanded',open);
}
el('menu').onclick=()=>menu(!el('nav').classList.contains('open'));
function route() {
  let id=location.hash.slice(1), i=idx(id);
  menu(false);
  if(i>=0||id==='livre') {
    if(i<0) i=idx(lastPage)>=0?idx(lastPage):0;
    toggleIndex(false);
    render(i);remember(data[i].id);
    el('title').focus({preventScroll:true});
    el('page').scrollIntoView();
  }else if(id==='sommaire'){
    toggleIndex(true);
    el('livre').scrollIntoView();
  }else if(!id||id==='accueil'){
    document.title='Le livre du Challenge 100 jours · LN-IA · Automne 2026';
    window.scrollTo(0,0);
  }else if(id==='edition')el('edition').scrollIntoView();
}
function go(id){if(location.hash==='#'+id)route();else location.hash=id}
document.addEventListener('click',e=>{
  const a=e.target.closest('a[href^="#"]');
  if(!a||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
  e.preventDefault();
  if(a.closest('dialog'))a.closest('dialog').close();
  go(a.hash.slice(1));
});
el('prev').onclick=el('previous').onclick=()=>{if(current)go(data[current-1].id)};
el('next').onclick=el('forward').onclick=()=>go(data[current+1]?.id||'sommaire');
window.addEventListener('hashchange',route);
document.addEventListener('keydown',e=>{
  if(e.key==='Escape')menu(false);
  if(document.querySelector('dialog[open]')||e.altKey||e.ctrlKey||e.metaKey||e.shiftKey||e.target.isContentEditable||['INPUT','TEXTAREA','SELECT','BUTTON','A'].includes(e.target.tagName))return;
  if(e.key==='ArrowRight'&&current<data.length-1) {e.preventDefault();go(data[current+1].id)}
  if(e.key==='ArrowLeft'&&current>0) {e.preventDefault();go(data[current-1].id)}
});
render(0);
route();
all('[data-close]').forEach(b=>b.onclick=()=>b.closest('dialog').close());
all('dialog').forEach(d=>d.addEventListener('click',e=>{
  const box=d.getBoundingClientRect();
  if(e.target===d&&(e.clientX<box.left||e.clientX>box.right||e.clientY<box.top||e.clientY>box.bottom))d.close();
}));
const clean=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]/g,' ');
function gallery(){
  const words=clean(el('search').value).split(/\s+/).filter(Boolean);
  const matches=data.filter(r=>{
    if(el('kind').value && r.type!==el('kind').value)return false;
    if(el('filter').value && r.module!==Number(el('filter').value))return false;
    const s=clean([r.id,label(r),modId(r.module),r.titre,r.production,r.commentaire].join(' '));
    return words.every(w=>s.includes(w));
  });
  el('results').textContent=matches.length+' affiche'+(matches.length===1?'':'s');
  el('tiles').innerHTML=matches.map(r=>`<a href="#${r.id}" ${r.id===data[current].id?'aria-current="page"':''}><img loading="lazy" src="${r.image}" alt=""><b>${label(r)}</b>${esc(r.titre)}</a>`).join('')||'<p>Aucun résultat. Essayez un autre titre ou changez de module.</p>';
}
all('[data-gallery]').forEach(b=>b.onclick=()=>{
  menu(false);el('search').value='';el('filter').value='';el('kind').value=b.dataset.gallery||'seance';gallery();
  el('gallery').showModal();el('gallery').scrollTop=0;el('search').focus({preventScroll:true});
});
el('filter').onchange=el('kind').onchange=el('search').oninput=gallery;
el('clear-filters').onclick=()=>{el('search').value='';el('filter').value='';el('kind').value='seance';gallery();el('search').focus()};
el('zoom').onclick=()=>{
  const r=data[current];
  el('large').src=r.png||r.image;el('large').alt=el('poster').alt;
  el('lb-caption').textContent=label(r)+' · '+r.titre;
  el('large').classList.remove('full');el('plus').textContent='Taille réelle';el('lightbox').showModal();
};
el('large').onclick=el('plus').onclick=()=>{
  const full=el('large').classList.toggle('full');
  el('plus').textContent=full?'Ajuster':'Taille réelle';
  el('canvas').scrollTo(0,0);
};
async function copy(s,button,caption){
  try {
    await navigator.clipboard.writeText(s);
    const old=button.innerHTML;
    button.textContent=caption;button.disabled=true;
    setTimeout(()=>{button.innerHTML=old;button.disabled=false},1700);
  } catch {
    el('fallback').querySelector('h2').textContent=caption==='Lien copié'?'Copiez ce lien':'Copiez le prompt';
    el('url').value=s;el('fallback').showModal();el('url').select();
  }
}
el('share').onclick=()=>copy(location.href.split('#')[0]+'#'+data[current].id,el('share'),'Lien copié');
const noteKey='lnia-carnet-automne-2026';
let work={};
try{
  const stored=JSON.parse(readLocal(noteKey)||'{}');
  if(stored && typeof stored==='object' && !Array.isArray(stored))work=stored;
}catch{storageOK=false}
const proof=[
  ['prompt','Prompt utilisé','Copiez la consigne exécutée dans votre assistant IA.'],
  ['version','Livrable corrigé','Indiquez le nom du fichier, son emplacement et une correction expliquée.'],
  ['preuve','Preuve datée','Notez la date, le test effectué et son résultat. Conservez la capture ou le fichier à côté de ce carnet.'],
  ['decision','Engagement personnel','Précisez votre prochaine action et la date prévue.']
];
function fields(m){
  const list=sessions(m).map(r=>[r.id,r.id+' · '+r.titre,r.production]);
  if(m===1)return [...list,...proof];
  return [...list,['bilan'+m,'Bilan du module','Quelle correction retenez-vous ? Où se trouve votre preuve datée ?']];
}
function notice(){
  el('local').textContent=storageOK?'Vos notes restent dans ce navigateur. Exportez-les pour les conserver avec vos fichiers.':'La sauvegarde locale est indisponible. Exportez vos notes avant de quitter la page.';
}
function showFields(focusId){
  const m=Number(el('which').value);
  el('fields').innerHTML=fields(m).map(([id,title,hint])=>`<section><label for="field-${id}">${esc(title)}</label><p id="hint-${id}">${esc(hint)}</p><textarea id="field-${id}" aria-describedby="hint-${id}" rows="3" data-field="${id}"></textarea></section>`).join('');
  all('[data-field]').forEach(t=>{t.value=work[t.dataset.field]||''});
  notice();el('status').textContent='';el('notes').scrollTop=0;
  if(focusId && el('field-'+focusId)){
    const t=el('field-'+focusId);t.focus({preventScroll:true});t.scrollIntoView({block:'center'});
  }
}
el('fields').oninput=e=>{
  const key=e.target.dataset.field;
  if(!key)return;
  work[key]=e.target.value;
  storageOK=writeLocal(noteKey,JSON.stringify(work));notice();
  el('status').textContent=storageOK?'Enregistré dans ce navigateur.':'Pensez à exporter vos notes.';
};
all('[data-notes]').forEach(b=>b.onclick=()=>{
  menu(false);const r=data[current];el('which').value=r.module;
  el('notes').showModal();showFields(b.classList.contains('notebook')?null:r.id);
});
el('which').onchange=()=>showFields();
function downloadNotes(entire){
  const m=Number(el('which').value);
  const rows=['# Mon carnet LN-IA · Challenge 100 jours','Relance d’automne 2026','Export du '+new Date().toLocaleDateString('fr-FR')+' · Les fichiers de preuve sont à joindre séparément.'];
  for(const mod of modules.filter(r=>entire||r.module===m)){
    rows.push('## '+label(mod)+' · '+mod.titre);
    for(const [id,title] of fields(mod.module)){
      rows.push('### '+title,String(work[id]||'').trim()||'À compléter');
    }
  }
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([rows.join('\n\n')+'\n'],{type:'text/markdown;charset=utf-8'}));
  a.download='Carnet-LN-IA-'+(entire?'Automne-2026':modId(m))+'.md';
  a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000);
  el('status').textContent='Export demandé : '+a.download;
}
el('export').onclick=()=>downloadNotes(false);
el('all').onclick=()=>downloadNotes(true);
