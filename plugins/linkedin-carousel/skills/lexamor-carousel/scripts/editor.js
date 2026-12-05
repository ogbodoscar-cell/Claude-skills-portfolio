
(()=>{
const fields=[...document.querySelectorAll('.ed')];
const orig={};fields.forEach(f=>{orig[f.dataset.k]=f.textContent;f.contentEditable='plaintext-only';if(f.contentEditable!=='plaintext-only')f.contentEditable='true';f.spellcheck=true;});
const $=id=>document.getElementById(id), status=t=>{$('status').textContent=t};
let sizes={}, last=null, db=null, dirty=false;
function fit(){document.querySelectorAll('.wrap').forEach(w=>{const fr=w.querySelector('.frame'),s=w.querySelector('.slide');s.style.transform='scale('+(fr.clientWidth/1080)+')';});check();}
function check(){document.querySelectorAll('.wrap').forEach(w=>{const m=w.querySelector('.main');let bottom=m.offsetTop+m.offsetHeight;
 const limit=Number(w.querySelector('.slide').dataset.limit);w.classList.toggle('over',bottom>limit);});}
function state(){const text={};fields.forEach(f=>{const t=f.innerText.replace(/\n+$/,'');if(t!==orig[f.dataset.k])text[f.dataset.k]=t;});return{text,sizes};}
function apply(d){if(!d)return;fields.forEach(f=>{const k=f.dataset.k;if(d.text&&typeof d.text[k]==='string')f.textContent=d.text[k];
 if(d.sizes&&typeof d.sizes[k]==='number'){f.style.fontSize=d.sizes[k]+'px';sizes[k]=d.sizes[k];}});check();}
function local(){try{localStorage.setItem('__KEY__',JSON.stringify(state()))}catch(e){}}
function changed(){dirty=true;status('Not saved yet');local();check();}
fields.forEach(f=>{f.addEventListener('focus',()=>last=f);f.addEventListener('input',changed);});
function size(d){if(!last){status('Tap a text first');return;}const k=last.dataset.k;const v=Math.round((sizes[k]||parseFloat(getComputedStyle(last).fontSize))+d);
 sizes[k]=Math.max(18,Math.min(120,v));last.style.fontSize=sizes[k]+'px';changed();}
['minus','plus'].forEach(id=>$(id).addEventListener('pointerdown',e=>e.preventDefault()));
$('minus').onclick=()=>size(-2);$('plus').onclick=()=>size(2);
$('save').onclick=async()=>{local();if(!db){status('Saved on this device only. Send me your changes in chat.');return;}
 status('Saving…');try{const s=state();await db.doc('carousel/__KEY__').set({text:s.text,sizes:s.sizes,savedAt:new Date().toISOString()});dirty=false;status('Saved. Tell me “saved” in chat.');}
 catch(e){status('Could not save. Try again.');}};
let armed=0;$('reset').onclick=()=>{if(Date.now()-armed>4000){armed=Date.now();status('Tap Reset again to undo all your edits');return;}
 fields.forEach(f=>{f.textContent=orig[f.dataset.k];f.style.fontSize='';});sizes={};changed();status('Original restored. Tap Save to keep it.');};
addEventListener('resize',fit);fit();document.fonts&&document.fonts.ready.then(check);
try{apply(JSON.parse(localStorage.getItem('__KEY__')))}catch(e){}
(async()=>{try{db=window.claude?await window.claude.use('db'):null;if(!db)return;const snap=await db.doc('carousel/__KEY__').get();
 if(!dirty&&snap&&snap.exists){apply(snap.data());status('Your saved edits are loaded');}}catch(e){}})();
})();
