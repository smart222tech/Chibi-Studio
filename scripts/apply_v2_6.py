from pathlib import Path
import sys,re
root=Path(sys.argv[1]); game=root/'app/src/main/assets/game'
p=game/'index.html'; h=p.read_text(encoding='utf-8')
if 'anime-scenes.js' not in h:
    h=h.replace('</head>','<link rel="stylesheet" href="anime-scenes.css"></head>')
    h=h.replace('</body>','<script src="anime-scenes.js"></script></body>')
    p.write_text(h,encoding='utf-8')
(game/'anime-scenes.css').write_text("""
/* CHIBI_ANIME_SCENES_26 */
.room-preview{isolation:isolate}
.room-preview .room-wall{background-image:linear-gradient(180deg,var(--scene-light,transparent),transparent 75%),repeating-linear-gradient(90deg,transparent 0 39px,#ffffff16 40px 41px);transition:background-image .2s}
.room-preview .room-window{box-shadow:0 3px 12px #50385d44;border:3px solid #fff9;border-radius:12px;background:var(--scene-window,#cdeeff);text-shadow:0 2px 6px #fff}
.anime-scene-picker{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:10px;border-radius:16px;background:#fff0f8;color:#50385d;margin:8px 0}
.anime-scene-picker button{border:2px solid #d5b9e2;border-radius:14px;background:#fff;color:#50385d;padding:8px 12px;font:inherit;cursor:pointer}
.anime-scene-picker button[aria-pressed=true]{border-color:#d94f95;background:#ffe0ef}
.anime-scene-picker button:focus-visible{outline:2px solid #713c94}
""",encoding='utf-8')
(game/'anime-scenes.js').write_text(r"""
/* CHIBI_ANIME_SCENES_26: room lighting, independent of furniture and saves */
(function(){
 const moods=[
 {id:'day',icon:'☀️',names:['Daylight','Tageslicht','Дневной свет','Денне світло'],light:'#fff8d599',window:'#cdeeff'},
 {id:'sunset',icon:'🌅',names:['Sunset','Sonnenuntergang','Закат','Захід сонця'],light:'#ff986c99',window:'#ffc39b'},
 {id:'night',icon:'🌙',names:['Moonlight','Mondlicht','Лунный свет','Місячне світло'],light:'#7474cb88',window:'#302d65'},
 {id:'magic',icon:'✨',names:['Magic','Magie','Магия','Магія'],light:'#cf8fff88',window:'#dfbaff'}
 ];
 const labels=['Scene lighting','Szenenlicht','Освещение сцены','Освітлення сцени'];
 const langs=['en','de','ru','uk'];
 let selected='day';
 try{selected=localStorage.getItem('chibi.scene.light')||'day';}catch(e){}
 function lang(){const l=(document.documentElement.lang||'en').toLowerCase().split('-')[0];return Math.max(0,langs.indexOf(l));}
 function apply(preview){
  const m=moods.find(x=>x.id===selected)||moods[0];
  preview.style.setProperty('--scene-light',m.light);
  preview.style.setProperty('--scene-window',m.window);
  const win=preview.querySelector('.room-window');
  const symbol={day:'☁️',sunset:'🌅',night:'🌙',magic:'✨'}[m.id];if(win&&win.textContent!==symbol)win.textContent=symbol;
 }
 function mount(){
  const preview=document.querySelector('#roomContent .room-preview');if(!preview)return;
  apply(preview);
  if(document.querySelector('#roomContent .anime-scene-picker'))return;
  const panel=document.createElement('div');panel.className='anime-scene-picker';
  const l=lang(),label=document.createElement('strong');label.textContent=labels[l];panel.appendChild(label);
  moods.forEach(m=>{
   const b=document.createElement('button');b.type='button';b.textContent=m.icon+' '+m.names[l];b.setAttribute('aria-pressed',String(m.id===selected));
   b.onclick=()=>{selected=m.id;try{localStorage.setItem('chibi.scene.light',selected);}catch(e){}apply(preview);panel.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));};
   panel.appendChild(b);
  });
  preview.insertAdjacentElement('afterend',panel);
 }
 let pending=false;
 const observer=new MutationObserver(()=>{if(!pending){pending=true;requestAnimationFrame(()=>{pending=false;mount();});}});
 observer.observe(document.body,{childList:true,subtree:true});
 mount();
})();
""",encoding='utf-8')
b=root/'app/build.gradle.kts'; s=b.read_text(encoding='utf-8')
s=re.sub(r'versionCode\s*=\s*\d+','versionCode = 17',s)
s=re.sub(r'versionName\s*=\s*"[^"]+"','versionName = "2.6"',s)
b.write_text(s,encoding='utf-8')
print('Applied anime scene lighting 2.6')
