from pathlib import Path
import re, sys
root = Path(sys.argv[1])
game = root / 'app/src/main/assets/game'
index = game / 'index.html'
html = index.read_text(encoding='utf-8')
if 'room-presets.js' not in html:
    html = html.replace('</head>', '<link rel="stylesheet" href="room-presets.css"></head>')
    html = html.replace('</body>', '<script src="room-presets.js"></script></body>')
    index.write_text(html, encoding='utf-8')
(game / 'room-presets.css').write_text(r'''/* CHIBI_ROOM_PRESETS_STYLE_27 */
.room-presets{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:10px 0;padding:12px;border:1px solid #ead8f1;border-radius:16px;background:linear-gradient(135deg,#fff5fa,#f4f0ff);color:#59466c}
.room-presets strong{font-size:12px;margin-right:4px}
.room-presets button{border:1px solid #d9c2e8;border-radius:12px;padding:8px 11px;background:#fff;color:#654c78;font:inherit;font-size:11px;font-weight:800;cursor:pointer;min-height:36px}
.room-presets button:focus-visible{outline:3px solid #d65b9a;outline-offset:2px}
.room-presets button:active{transform:scale(.97)}
.room-presets button.has-save{background:#fce5f1;border-color:#e7a9c8}
.room-presets .preset-note{flex-basis:100%;font-size:10px;opacity:.78}
@media(max-width:600px){.room-presets{gap:6px;padding:9px}.room-presets button{flex:1 1 28%;padding:8px 6px}}
''', encoding='utf-8')
(game / 'room-presets.js').write_text(r'''/* CHIBI_ROOM_PRESETS_27: three local room-layout slots; legacy save remains untouched */
(function(){
 'use strict';
 const KEY='chibi_room_presets_v1';
 const LANGS={
  en:{title:'Room blueprints',save:'Save',load:'Apply',empty:'Empty',note:'Save up to three room layouts on this device.',saved:'Room layout saved!',loaded:'Room layout applied!',bad:'This saved layout is not valid.'},
  de:{title:'Zimmer-Vorlagen',save:'Speichern',load:'Anwenden',empty:'Leer',note:'Speichere bis zu drei Zimmer auf diesem Gerät.',saved:'Zimmerlayout gespeichert!',loaded:'Zimmerlayout angewendet!',bad:'Dieses gespeicherte Layout ist ungültig.'},
  ru:{title:'Шаблоны комнаты',save:'Сохранить',load:'Применить',empty:'Пусто',note:'Можно сохранить до трёх вариантов комнаты на устройстве.',saved:'Комната сохранена!',loaded:'Обстановка применена!',bad:'Сохранённый вариант повреждён.'},
  uk:{title:'Шаблони кімнати',save:'Зберегти',load:'Застосувати',empty:'Порожньо',note:'Можна зберегти до трьох варіантів кімнати на пристрої.',saved:'Кімнату збережено!',loaded:'Обстановку застосовано!',bad:'Збережений варіант пошкоджено.'}
 };
 const lang=()=>LANGS[(document.documentElement.lang||'en').toLowerCase().split('-')[0]]||LANGS.en;
 const read=()=>{try{const x=JSON.parse(localStorage.getItem(KEY)||'{}');return x&&typeof x==='object'?x:{};}catch(e){return {};}};
 const write=x=>{try{localStorage.setItem(KEY,JSON.stringify(x));return true;}catch(e){return false;}};
 const validRoom=x=>x&&['pink','lavender','mint','night'].includes(x.wall)&&['wood','cloud','tile'].includes(x.floor)&&Array.isArray(x.items)&&x.items.length<=12&&x.items.every(i=>i&&typeof i.id==='string'&&Number.isFinite(i.x)&&i.x>=3&&i.x<=97&&Number.isFinite(i.y)&&i.y>=5&&i.y<=95&&Number.isFinite(i.rot||0));
 function toast(text){if(typeof window.toast==='function')window.toast(text);else{const t=document.querySelector('#toast');if(t){t.textContent=text;t.classList.remove('hidden');setTimeout(()=>t.classList.add('hidden'),1800);}}}
 function render(){
  const host=document.querySelector('#roomContent');
  if(!host||!host.querySelector('.room-preview')||host.querySelector('.room-presets'))return;
  const t=lang(),saved=read(),panel=document.createElement('section');panel.className='room-presets';panel.setAttribute('aria-label',t.title);
  const heading=document.createElement('strong');heading.textContent='📐 '+t.title;panel.appendChild(heading);
  for(let n=1;n<=3;n++){
   const slot='slot'+n,has=!!saved[slot],saveBtn=document.createElement('button');
   saveBtn.type='button';saveBtn.textContent='💾 '+t.save+' '+n;saveBtn.setAttribute('aria-label',t.save+' room preset '+n);
   saveBtn.onclick=()=>{
    const room=typeof S!=='undefined'&&S.room;if(!room)return;
    const snap={wall:room.wall,floor:room.floor,items:room.items.map(i=>({id:i.id,x:i.x,y:i.y,rot:i.rot||0}))};
    const next=read();next[slot]=snap;if(!write(next)){toast('Storage unavailable');return;}toast(t.saved);panel.remove();render();
   };
   panel.appendChild(saveBtn);
   const loadBtn=document.createElement('button');loadBtn.type='button';loadBtn.className=has?'has-save':'';loadBtn.textContent=has?'✨ '+t.load+' '+n:'· '+n+' '+t.empty;loadBtn.disabled=!has;
   loadBtn.setAttribute('aria-label',has?t.load+' room preset '+n:'Empty room preset '+n);
   loadBtn.onclick=()=>{
    const snap=read()[slot];if(!validRoom(snap)||typeof S==='undefined'||!S.room){toast(t.bad);return;}
    S.room.wall=snap.wall;S.room.floor=snap.floor;S.room.items=snap.items.map(i=>({id:i.id,x:i.x,y:i.y,rot:i.rot||0}));S.room.selected=-1;
    if(typeof window.save==='function')save();if(typeof window.renderRoom==='function')renderRoom();toast(t.loaded);
   };
   panel.appendChild(loadBtn);
  }
  const note=document.createElement('small');note.className='preset-note';note.textContent=t.note;panel.appendChild(note);
  const tools=host.querySelector('.room-tools');if(tools)tools.insertAdjacentElement('beforebegin',panel);else host.appendChild(panel);
 }
 let queued=false;
 const observer=new MutationObserver(()=>{if(queued)return;queued=true;requestAnimationFrame(()=>{queued=false;render();});});
 observer.observe(document.body,{childList:true,subtree:true});
 render();
})();
''', encoding='utf-8')
build = root / 'app/build.gradle.kts'
text = build.read_text(encoding='utf-8')
text = re.sub(r'versionCode\s*=\s*\d+', 'versionCode = 18', text)
text = re.sub(r'versionName\s*=\s*"[^"]+"', 'versionName = "2.7"', text)
build.write_text(text, encoding='utf-8')
changelog = root / 'CHANGELOG.md'
if changelog.exists():
    old = changelog.read_text(encoding='utf-8')
    if '## 2.7' not in old:
        changelog.write_text('## 2.7\n- Added three saveable room-layout presets (save/apply) with English, German, Russian and Ukrainian labels.\n- Presets are stored separately from chibi_save_v1 to preserve existing character and room saves.\n- Added validation for restored room colors, floors, furniture positions and item count.\n\n' + old, encoding='utf-8')
print('Applied Chibi Studio 2.7 room layout presets')
