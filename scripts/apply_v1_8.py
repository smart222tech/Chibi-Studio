from pathlib import Path
import sys,re
root=Path(sys.argv[1]); game=root/'app/src/main/assets/game'

# Additional missing catalog and interface translations.
p=game/'i18n.js'; s=p.read_text()
extra=r"""
/* CHIBI_COMPLETE_TRANSLATIONS_18 */
Object.assign(WORDS,{
'Радость':['Joy','Freude','Радость','Радість'],'Звёздочки':['Starry','Sternchen','Звёздочки','Зірочки'],'Кошачьи':['Cat Eyes','Katzenaugen','Кошачьи','Котячі'],
'Подмигивает':['Wink','Zwinkern','Подмигивает','Підморгує'],'Влюблённые':['In Love','Verliebt','Влюблённые','Закохані'],'Мягкие':['Soft','Sanft','Мягкие','М’які'],
'Сердитые':['Angry','Wütend','Сердитые','Сердиті'],'Грустные':['Sad','Traurig','Грустные','Сумні'],'Без бровей':['No Brows','Keine Augenbrauen','Без бровей','Без брів'],
'Спокойный':['Calm','Ruhig','Спокойный','Спокійний'],'Удивление':['Surprised','Überrascht','Удивление','Здивування'],'Котик':['Kitty','Kätzchen','Котик','Котик'],
'Язык':['Tongue','Zunge','Язык','Язик'],'Клычок':['Fang','Fangzahn','Клычок','Іклик'],'Грусть':['Sorrow','Kummer','Грусть','Смуток'],
'Матроска':['Sailor Top','Matrosenoberteil','Матроска','Матроска'],'Куртка':['Jacket','Jacke','Куртка','Куртка'],'Свитер':['Sweater','Pullover','Свитер','Светр'],
'Кимоно':['Kimono','Kimono','Кимоно','Кімоно'],'Бальное':['Ball Gown','Ballkleid','Бальное','Бальна сукня'],'Длинная юбка':['Long Skirt','Langer Rock','Длинная юбка','Довга спідниця'],
'Пачка':['Tutu','Tutu','Пачка','Пачка'],'Туфли':['Dress Shoes','Schuhe','Туфли','Туфлі'],'Носочки':['Socks','Socken','Носочки','Шкарпетки'],
'Ничего':['None','Nichts','Ничего','Нічого'],'Ушки кошки':['Cat Ears','Katzenohren','Ушки кошки','Котячі вушка'],'Ушки зайки':['Bunny Ears','Hasenohren','Ушки зайки','Заячі вушка'],
'Бант':['Bow','Schleife','Бант','Бант'],'Цветок':['Flower','Blume','Цветок','Квітка'],'Наушники':['Headphones','Kopfhörer','Наушники','Навушники'],
'Рожки':['Little Horns','Hörnchen','Рожки','Ріжки'],'Нимб':['Halo','Heiligenschein','Нимб','Німб'],'Заколка':['Hair Clip','Haarspange','Заколка','Шпилька'],
'Лана':['Lana','Lana','Лана','Лана'],'Мия':['Mia','Mia','Мия','Мія'],'Кира':['Kira','Kira','Кира','Кіра'],'Ника':['Nika','Nika','Ника','Ніка'],
'Алиса':['Alice','Alice','Алиса','Аліса'],'Тим':['Tim','Tim','Тим','Тім'],'Лео':['Leo','Leo','Лео','Лео'],'Сэм':['Sam','Sam','Сэм','Сем'],'Эмма':['Emma','Emma','Эмма','Емма'],'Рин':['Rin','Rin','Рин','Рін'],'Юки':['Yuki','Yuki','Юки','Юкі'],'Макс':['Max','Max','Макс','Макс'],
'Sound effects':['Sound effects','Soundeffekte','Звуковые эффекты','Звукові ефекти'],'Background music':['Background music','Hintergrundmusik','Фоновая музыка','Фонова музика'],
'Music theme':['Music theme','Musikthema','Музыкальная тема','Музична тема'],'Original music collection':['Original music collection','Original-Musiksammlung','Коллекция оригинальной музыки','Колекція оригінальної музики'],
'Done':['Done','Fertig','Готово','Готово'],'Settings':['Settings','Einstellungen','Настройки','Налаштування'],'Music controls':['Music controls','Musiksteuerung','Управление музыкой','Керування музикою'],
'Music track':['Music track','Musiktitel','Музыкальная дорожка','Музичний трек'],'Language':['Language','Sprache','Язык','Мова'],
'♫ MUSIC ON':['♫ MUSIC ON','♫ MUSIK AN','♫ МУЗЫКА ВКЛ','♫ МУЗИКА УВІМК'],'♫ MUSIC OFF':['♫ MUSIC OFF','♫ MUSIK AUS','♫ МУЗЫКА ВЫКЛ','♫ МУЗИКА ВИМК'],
'Фон':['Background','Hintergrund','Фон','Тло'],'Сохранить':['Save','Speichern','Сохранить','Зберегти'],
'Шансы:':['Odds:','Chancen:','Шансы:','Шанси:'],'монет':['coins','Münzen','монет','монет'],'Редкий':['Rare','Selten','Редкий','Рідкісний'],'Супер-редкий':['Super Rare','Sehr selten','Супер-редкий','Дуже рідкісний'],
'Pixie Sweep':['Pixie Sweep','Pixie-Frisur','Стрижка пикси','Стрижка піксі'],'Side Ponytail':['Side Ponytail','Seitlicher Pferdeschwanz','Боковой хвост','Бічний хвіст'],
'Twin Braids':['Twin Braids','Zwei Zöpfe','Две косички','Дві косички'],'Top Knot':['Top Knot','Dutt','Пучок','Пучок'],
'Ripple Waves':['Ripple Waves','Wellen','Волнистые локоны','Хвилясті локони'],'Long Braid':['Long Braid','Langer Zopf','Длинная коса','Довга коса'],
'Zip Hoodie':['Zip Hoodie','Kapuzenjacke mit Reißverschluss','Худи на молнии','Худі на блискавці'],'Pinafore Dress':['Pinafore Dress','Latzkleid','Сарафан','Сарафан'],
'Tunic':['Tunic','Tunika','Туника','Туніка'],'Pajama Shirt':['Pajama Shirt','Schlafanzug-Oberteil','Пижамная кофта','Піжамна кофта'],
'Visor Glasses':['Visor Glasses','Visierbrille','Очки-визор','Окуляри-візор'],'Knit Beanie':['Knit Beanie','Strickmütze','Вязаная шапка','В’язана шапка'],
'Ribbon Clip':['Ribbon Clip','Schleifen-Haarspange','Заколка с лентой','Шпилька зі стрічкою'],'Star Earmuffs':['Star Earmuffs','Stern-Ohrenschützer','Наушники со звёздами','Навушники із зірками'],
'Crystal Tiara':['Crystal Tiara','Kristall-Tiara','Хрустальная тиара','Кришталева тіара']
});
"""
translator=r"""
const TEXT_ORIGINALS=new WeakMap(), ATTR_ORIGINALS=new WeakMap();
const WORD_ROWS=Object.values(WORDS).filter(v=>Array.isArray(v)&&v.length===4).sort((a,b)=>Math.max(...b.map(x=>x.length))-Math.max(...a.map(x=>x.length)));
function escapeRegExp(v){return v.replace(/[.*+?^$|(){}[\]\\]/g,'\\$&');}
function translateText(source){
 const lang=({en:0,de:1,ru:2,uk:3})[S.language]??0;let out=source;
 for(const row of WORD_ROWS){
  const from=row.find(v=>v&&new RegExp('(?<![\\p{L}\\p{N}])'+escapeRegExp(v)+'(?![\\p{L}\\p{N}])','u').test(out));
  if(from){const re=new RegExp('(?<![\\p{L}\\p{N}])'+escapeRegExp(from)+'(?![\\p{L}\\p{N}])','gu');out=out.replace(re,row[lang]);}
 }return out;
}
function translate(root){
 if(!root)return;const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;
 while(n=w.nextNode()){if(!TEXT_ORIGINALS.has(n))TEXT_ORIGINALS.set(n,n.nodeValue);const v=translateText(TEXT_ORIGINALS.get(n));if(n.nodeValue!==v)n.nodeValue=v;}
 if(root.querySelectorAll)root.querySelectorAll('[placeholder],[aria-label],[title]').forEach(e=>['placeholder','aria-label','title'].forEach(a=>{const val=e.getAttribute(a);if(val===null)return;let saved=ATTR_ORIGINALS.get(e);if(!saved){saved={};ATTR_ORIGINALS.set(e,saved);}if(!(a in saved))saved[a]=val;const v=translateText(saved[a]);if(val!==v)e.setAttribute(a,v);}));
}
function setLanguage(v){if(!LANGS[v])return;S.language=v;save();document.documentElement.lang=v;translate(document.body);if(typeof go==='function')go(screen);syncMusicDock();}
const observer=new MutationObserver(rs=>rs.forEach(r=>r.addedNodes.forEach(n=>{if(n.nodeType===3){TEXT_ORIGINALS.set(n,n.nodeValue);const v=translateText(n.nodeValue);if(v!==n.nodeValue)n.nodeValue=v;}else if(n.nodeType===1)translate(n);})));
observer.observe(document.body,{childList:true,subtree:true});
"""
if 'CHIBI_COMPLETE_TRANSLATIONS_18' not in s:
 a=s.index('function loc(s){'); b=s.index('function openSettings()',a)
 s=s[:a]+extra+'\n'+translator+'\n'+s[b:]
bad = r"function escapeRegExp(v){return v.replace(/[-[\]{}()*+?.,\^$|#\s]/g,'\\$&');}"
good = r"function escapeRegExp(v){return v.replace(/[.*+?^$|(){}[\]\\]/g,'\\$&');}"
s=s.replace(bad,good)
s=s.replace('Language / Sprache / Язык / Мова','Language').replace('<select id="musicTrack">','<select id="settingsMusicTrack">').replace('10 themes · offline','15 themes · offline')
s=s.replace("$('#musicTrack').onchange=e=>{S.musicTrack=+e.target.value;save();if(S.music)startMusic();sfx.select();};","$('#settingsMusicTrack').onchange=e=>{S.musicTrack=+e.target.value;save();if(S.music)startMusic();syncMusicDock();sfx.select();};")
s=s.replace('save();S.music?startMusic():stopMusic();if(S.music)sfx.select();','save();S.music?startMusic():stopMusic();syncMusicDock();if(S.music)sfx.select();')
p.write_text(s)

# Add five new original tracks and visible music controls.
p=game/'app.js'; s=p.read_text()
old="{name:'Festival Lights',bpm:120,wave:'triangle',notes:[523,659,784,1047,784,659,587,698,880,1047,880,698,494,587,740,988]}];"
new="""{name:'Festival Lights',bpm:120,wave:'triangle',notes:[523,659,784,1047,784,659,587,698,880,1047,880,698,494,587,740,988]},
{name:'Crystal Lagoon',bpm:84,wave:'sine',notes:[392,523,659,784,659,523,440,587,698,880,698,587,349,440,523,659]},
{name:'Kawaii Galaxy',bpm:136,wave:'square',notes:[784,988,1175,988,659,784,988,784,587,740,880,1175,988,880,740,659]},
{name:'Velvet Moon',bpm:72,wave:'triangle',notes:[294,370,440,494,440,370,262,330,392,440,392,330,247,311,370,415]},
{name:'Dream Carousel',bpm:112,wave:'sine',notes:[440,554,659,880,784,659,554,440,392,494,587,784,698,587,494,392]},
{name:'Bubblegum Pop',bpm:128,wave:'sawtooth',notes:[523,659,784,659,587,740,880,740,659,784,988,784,587,698,880,698]}];"""
if "name:'Crystal Lagoon'" not in s:
 if old not in s: raise SystemExit('v1.8: soundtrack insertion point not found')
 s=s.replace(old,new)
s=s.replace('s.musicTrack > 9','s.musicTrack > 14')
needle="function startMusic(){stopMusic();musicStep=0;if(S.music&&audioContext())musicTick();}"
if 'function syncMusicDock()' not in s:
 dock="\nfunction syncMusicDock(){const b=$('#btnMusic'),sel=$('#musicTrack');if(!b||!sel)return;b.textContent=S.music?'♫ MUSIC ON':'♫ MUSIC OFF';b.classList.toggle('playing',!!S.music);if(!sel.options.length)sel.innerHTML=TRACKS.map((t,i)=>'<option value=\"'+i+'\">'+(i+1)+'. '+t.name+'</option>').join('');sel.value=String(S.musicTrack);}"
 if needle not in s: raise SystemExit('v1.8: startMusic insertion point not found')
 s=s.replace(needle,needle+dock)
if "$('#playBack').onclick" not in s:s=s.replace("$('#btnBack').onclick = () => { sfx.tap(); window.onBack(); };","$('#btnBack').onclick = () => { sfx.tap(); window.onBack(); };\n$('#playBack').onclick=()=>{sfx.tap();go('games');};")
if "$('#btnMusic').onclick" not in s:s=s.replace("$('#btnSettings').onclick = openSettings;","$('#btnSettings').onclick = openSettings;\n$('#btnMusic').onclick=()=>{S.music=!S.music;save();S.music?startMusic():stopMusic();syncMusicDock();if(S.music)sfx.select();};\n$('#musicTrack').onchange=e=>{S.musicTrack=+e.target.value;save();if(S.music)startMusic();syncMusicDock();sfx.select();};")
if "syncMusicDock();\ngo('home');" not in s:s=s.replace("$('#btnSound').textContent = S.sound ? '🔊' : '🔇';\ngo('home');","$('#btnSound').textContent = S.sound ? '🔊' : '🔇';\nsyncMusicDock();\ngo('home');")
s=s.replace('10 themes · offline','15 themes · offline'); p.write_text(s)

p=game/'index.html'; h=p.read_text()
h=h.replace('<button id="btnBack" class="round" aria-label="Назад">‹</button>','<button id="btnBack" class="round" aria-label="Back">← Back</button>')
needle='<button id="btnSound" class="round" aria-label="Sound">🔊</button><button id="btnSettings" class="round" aria-label="Settings">⚙️</button>'
if 'id="musicDock"' not in h:h=h.replace(needle,'<div id="musicDock" aria-label="Music controls"><button id="btnMusic" type="button">♫ MUSIC OFF</button><select id="musicTrack" aria-label="Music track"></select></div>\n  '+needle)
if 'id="playBack"' not in h:h=h.replace('<canvas id="cv"></canvas>\n  <div id="hud"></div>','<canvas id="cv"></canvas>\n  <button id="playBack" type="button">← Back</button>\n  <div id="hud"></div>')
h=re.sub(r'\n<script src="i18n\.js"></script>','',h)
if '<script src="i18n.js"></script>' not in h:h=h.replace('<script src="app.js"></script>','<script src="app.js"></script>\n<script src="i18n.js"></script>')
p.write_text(h)

p=game/'games.js'; g=p.read_text(); marker=chr(36)+'{Math.floor(time)} с</span>'; p.write_text(g.replace(marker,marker.replace(' с',' sec')))

css=game/'style.css'; c=css.read_text()
style=r"""
/* Chibi Studio 1.8 — clearer navigation, persistent music controls and readable panels */
#topbar{gap:1vw;padding:0 1.4vw}
#btnBack{width:auto;min-width:12vh;height:7.6vh;padding:0 1.8vw;border-radius:22px;background:linear-gradient(180deg,#fff,#eee7ff);border:3px solid #8e6be0;color:#6038b7;font-size:2.9vh;font-weight:900;box-shadow:0 3px 0 #c4b2f0;white-space:nowrap;visibility:hidden}
#btnBack:focus-visible,#btnMusic:focus-visible,#musicTrack:focus-visible{outline:4px solid #ffbd59;outline-offset:2px}
#title{font-size:clamp(18px,4.2vh,34px);min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#musicDock{display:flex;align-items:center;gap:.45vw;padding:.45vh .55vw;border:2px solid #c8b5ff;border-radius:18px;background:rgba(255,255,255,.92);box-shadow:0 2px 0 rgba(122,79,216,.14);min-width:0}
#btnMusic{height:6.5vh;min-height:28px;padding:0 1vw;border-radius:13px;background:#eee8ff;color:#6240b0;border:2px solid #c8b5ff;font-size:clamp(10px,2.1vh,17px);font-weight:900;white-space:nowrap}
#btnMusic.playing{background:linear-gradient(135deg,#d9fff0,#b8f3d9);border-color:#59c99b;color:#176b4a}
#musicTrack{width:clamp(100px,14vw,190px);height:6.5vh;min-height:28px;padding:0 .7vw;border:2px solid #c8b5ff;border-radius:12px;background:#fff;color:#4a3a66;font-family:inherit;font-size:clamp(10px,1.9vh,15px);font-weight:800;max-width:18vw}
#coins{font-size:clamp(15px,3.2vh,27px);padding:.35vh 1vw;white-space:nowrap}.round{width:7vh;height:7vh;min-width:30px;min-height:30px;flex-shrink:0}
.gcard b{font-size:clamp(15px,3.5vh,28px)}.gcard small{font-size:clamp(11px,2.5vh,20px);line-height:1.28}
.mission{font-size:clamp(12px,2.35vh,19px);line-height:1.25;padding:.8vh .9vw}.mission-top b{font-size:clamp(15px,3vh,24px)}.mission-top small{font-size:clamp(11px,2vh,16px);line-height:1.25}
.mission-foot{font-size:clamp(12px,2.25vh,18px)}.level-line{font-size:clamp(12px,2.2vh,18px);padding:.55vh .9vw}.badge-row small{font-size:clamp(12px,2.5vh,19px);line-height:1.25}
.modal-box p,.settings-row{font-size:clamp(14px,3vh,23px);line-height:1.3}.modal-box h2{font-size:clamp(22px,5vh,38px)}.toast{font-size:clamp(14px,3vh,22px);max-width:88vw;text-align:center;line-height:1.25}
#crName{font-size:clamp(14px,3vh,22px)}.tab{font-size:clamp(13px,2.8vh,22px)}.item .rar{font-size:clamp(11px,2.3vh,18px)}.odds{font-size:clamp(12px,2.3vh,18px);line-height:1.35}
#playBack{position:absolute;top:2vh;left:2vw;z-index:8;height:7vh;padding:0 2vw;border-radius:18px;background:rgba(255,255,255,.94);border:3px solid #8e6be0;color:#6038b7;font-size:clamp(14px,2.7vh,22px);font-weight:900;box-shadow:0 3px 0 #c4b2f0}
@media(max-width:700px){#topbar{gap:.7vw;padding:0 .8vw}#btnBack{min-width:9vh;padding:0 1vw;font-size:2.4vh}#musicDock{gap:.25vw;padding:.25vh .3vw}#btnMusic{padding:0 .55vw;font-size:1.7vh}#musicTrack{width:15vw;max-width:15vw;font-size:1.5vh;padding:0 .3vw}#coins{padding:.3vh .6vw;font-size:2.7vh}}
@media(max-height:500px){#btnBack,#btnMusic,#musicTrack{height:6.5vh}.mission{font-size:clamp(11px,2.2vh,15px)}.mission-top small{font-size:clamp(10px,1.9vh,14px)}.mission-foot{font-size:clamp(11px,2.1vh,15px)}.badge-row small{font-size:clamp(11px,2.2vh,15px)}}
"""
if 'Chibi Studio 1.8' not in c:css.write_text(c+'\n'+style)
p=root/'app/build.gradle.kts'; p.write_text(p.read_text().replace('versionCode = 8','versionCode = 9').replace('versionName = "1.7"','versionName = "1.8"'))
print('Applied Chibi Studio 1.8')


# Chibi Studio 1.9 — Adventure mode.
idx=game/'index.html'; h=idx.read_text()
if 'id="story"' not in h:
 h=h.replace('    <button class="big b4" data-go="gacha"><span>✨</span>Гача</button>','    <button class="big b4" data-go="gacha"><span>✨</span>Гача</button>\n    <button class="big b5" data-go="story"><span>🗺️</span>Adventure</button>')
 h=h.replace('</section>\n<section id="play" class="screen">','</section>\n<section id="story" class="screen"><div id="storyMap"></div></section>\n<section id="play" class="screen">')
idx.write_text(h)

app=game/'app.js'; s=app.read_text()
if 'CHIBI_ADVENTURE_MODE_19' not in s:
 s=s.replace("  if (!Number.isInteger(s.musicTrack) || s.musicTrack < 0 || s.musicTrack > 14) s.musicTrack = 0;","  if (!Number.isInteger(s.musicTrack) || s.musicTrack < 0 || s.musicTrack > 14) s.musicTrack = 0;\n  if (!s.story || !Array.isArray(s.story.completed)) s.story = { completed: [], active: null };\n  if (!('active' in s.story)) s.story.active = null;")
 s=s.replace("let screen = 'home';\nconst TITLES = { home: 'Чиби Студия', create: 'Персонаж', studio: 'Студия', games: 'Мини-игры', gacha: 'Гача', play: '' };", """let screen = 'home';
const TITLES = { home: 'Чиби Студия', create: 'Персонаж', studio: 'Студия', games: 'Мини-игры', gacha: 'Гача', story: 'Adventure', play: '' };
/* CHIBI_ADVENTURE_MODE_19 */
const STORY_WORLDS=[
{id:'meadow',name:'Star Meadow',emoji:'🌸',desc:'Help the tiny star spirits restore the garden.',quests:[
{id:'meadow1',title:'Catch the fallen stars',game:'stars',gameName:'Starfall',target:12,unit:'points',reward:30,emoji:'⭐'},
{id:'meadow2',title:'Bubble garden',game:'bubbles',gameName:'Bubble Pop',target:15,unit:'points',reward:35,emoji:'🫧'},
{id:'meadow3',title:'Meet the little friends',game:'mole',gameName:'Cute Friends',target:12,unit:'points',reward:40,emoji:'🐹'}]},
{id:'lagoon',name:'Crystal Lagoon',emoji:'🪷',desc:'Find the crystal key hidden beneath the waves.',quests:[
{id:'lagoon1',title:'Colorful coral',game:'color',gameName:'Color Quest',target:12,unit:'points',reward:45,emoji:'🎨'},
{id:'lagoon2',title:'Dodge the comets',game:'dodge',gameName:'Space Dash',target:12,unit:'points',reward:50,emoji:'☄️'},
{id:'lagoon3',title:'Remember the pearls',game:'simon',gameName:'Magic Memory',target:10,unit:'points',reward:55,emoji:'🔮'}]},
{id:'sky',name:'Cloud Kingdom',emoji:'☁️',desc:'Reach the sky castle and awaken its music.',quests:[
{id:'sky1',title:'Jump to the clouds',game:'jump',gameName:'Hop & Run',target:18,unit:'meters',reward:60,emoji:'🏃'},
{id:'sky2',title:'Dance with the stars',game:'rhythm',gameName:'Beat Star',target:18,unit:'points',reward:65,emoji:'🎵'},
{id:'sky3',title:'Fruit festival',game:'basket',gameName:'Fruit Rain',target:18,unit:'points',reward:75,emoji:'🍓'}]}
];
function storyCompleted(id){return S.story.completed.includes(id);}
function storyWorldOpen(i){return i===0||STORY_WORLDS.slice(0,i).every(w=>w.quests.every(q=>storyCompleted(q.id)));}
function storyQuestOpen(wi,qi){const w=STORY_WORLDS[wi];return storyWorldOpen(wi)&&(qi===0||w.quests.slice(0,qi).every(q=>storyCompleted(q.id)));}
function renderStory(){
 const done=S.story.completed.length,total=9;
 $('#storyMap').innerHTML='<div class="story-head"><div><b>✨ Story Journey</b><small>Explore magical worlds, complete quests and earn bonus coins.</small></div><strong>🏆 '+done+' / '+total+'</strong></div><div class="story-progress"><i style="width:'+(done/total*100)+'%"></i></div><div class="story-worlds">'+STORY_WORLDS.map((w,wi)=>{const open=storyWorldOpen(wi),wc=w.quests.filter(q=>storyCompleted(q.id)).length;return '<article class="story-world '+(open?'':'locked')+'" style="--world:'+['#ffb3d3','#85d8ef','#b4a1ff'][wi]+'"><div class="world-top"><span>'+w.emoji+'</span><div><b>'+w.name+'</b><small>'+w.desc+'</small></div><strong>'+(open?wc+'/3':'🔒')+'</strong></div><div class="story-quests">'+w.quests.map((q,qi)=>{const complete=storyCompleted(q.id),available=storyQuestOpen(wi,qi);return '<button class="story-quest '+(complete?'complete':available?'available':'locked')+'" data-quest="'+q.id+'" '+(available&&!complete?'':'disabled')+'><span class="quest-icon">'+(complete?'🌟':available?q.emoji:'🔒')+'</span><span class="quest-copy"><b>'+(qi+1)+'. '+q.title+'</b><small>'+(complete?'Quest completed':available?'Play '+q.gameName+' · reach '+q.target+' '+q.unit:'Complete the previous quest first')+'</small></span><strong>'+(complete?'✓':'+'+q.reward+' 🪙')+'</strong></button>';}).join('')+'</div></article>';}).join('')+'</div>';
 $$('#storyMap [data-quest]').forEach(b=>b.onclick=()=>{const q=STORY_WORLDS.flatMap(w=>w.quests).find(x=>x.id===b.dataset.quest);if(!q||!b.classList.contains('available'))return;S.story.active=q.id;save();sfx.select();go('play');window.startGame(q.game);});
}
""")
 s=s.replace("({ home: renderHome, create: renderCreate, studio: renderStudio, games: renderGames, gacha: renderGacha }[name] || (() => {}))();","({ home: renderHome, create: renderCreate, studio: renderStudio, games: renderGames, gacha: renderGacha, story: renderStory }[name] || (() => {}))();")
 s=s.replace("  save();if(screen==='games')renderGames();\n};","""  const active=S.story&&S.story.active;
  if(active){const q=STORY_WORLDS.flatMap(w=>w.quests).find(x=>x.id===active);if(q&&q.game===name){if(score>=q.target&&!storyCompleted(q.id)){S.story.completed.push(q.id);S.coins=(S.coins||0)+q.reward;$('#coinsN').textContent=S.coins;window.__storyResult={completed:true,title:q.title,reward:q.reward};}else{window.__storyResult={completed:false,title:q.title,target:q.target,unit:q.unit};}S.story.active=null;}}
  save();if(screen==='games')renderGames();
};""")
 s=s.replace("if (screen === 'play' && name !== 'play' && window.stopGame) window.stopGame();","if (screen === 'play' && name !== 'play' && window.stopGame) { window.stopGame(); if(S.story)S.story.active=null; save(); }")
app.write_text(s)

# Prevent repeated completion callbacks from multiplying XP, achievements and daily progress.
games=game/'games.js'; g=games.read_text()
line="    if (window.recordGameResult) window.recordGameResult(name, score, coins);\n"
if g.count(line)>1:
 first=g.find(line); pos=first+len(line)
 while g.startswith(line,pos): g=g[:pos]+g[pos+len(line):]
if 'CHIBI_STORY_RESULT_19' not in g:
 start=g.index(line)
 end=g.index("\n    document.getElementById('gMenu')",start)
 replacement="""    if (window.recordGameResult) window.recordGameResult(name, score, coins);
    const storyResult=window.__storyResult;window.__storyResult=null;
    addCoins(coins); save(); if (coins > 0) sfx.coin();
    const storyLine=storyResult?(storyResult.completed?'<p class="story-win">🌟 Quest complete: <b>'+storyResult.title+'</b><br>Bonus: +'+storyResult.reward+' 🪙</p>':'<p class="story-hint">📖 '+storyResult.title+': reach '+storyResult.target+' '+storyResult.unit+' to complete this quest.</p>'):'';
    modal('<h2>'+(rec && score > 0 ? '🏆 Новый рекорд!' : 'Игра окончена')+'</h2>'+storyLine+'<p>Очки: <b>'+score+'</b></p><p>Рекорд: '+S.best[name]+'</p><p>Монеты: <b>+'+coins+' 🪙</b></p><div class="row"><button class="pill" id="gMenu">🏠 Меню</button><button class="pill hot" id="gAgain">↻ Ещё раз</button></div>');
"""
 g=g[:start]+replacement+g[end:]
 g=g.replace("CHIBI_STORY_RESULT_19","CHIBI_STORY_RESULT_19")
 # Mark the exact once-only story-result patch.
 g=g.replace("const storyResult=window.__storyResult;", "/* CHIBI_STORY_RESULT_19 */\n    const storyResult=window.__storyResult;")
games.write_text(g)

i18n=game/'i18n.js'; t=i18n.read_text()
if 'CHIBI_ADVENTURE_TRANSLATIONS_19' not in t:
 t += r"""
/* CHIBI_ADVENTURE_TRANSLATIONS_19 */
Object.assign(WORDS,{
'Adventure':['Adventure','Abenteuer','Приключение','Пригода'],'Story Journey':['Story Journey','Geschichtenreise','Сюжетное путешествие','Сюжетна подорож'],
'Explore magical worlds, complete quests and earn bonus coins.':['Explore magical worlds, complete quests and earn bonus coins.','Erkunde magische Welten, erfülle Quests und verdiene Bonusmünzen.','Исследуй волшебные миры, выполняй задания и получай бонусные монеты.','Досліджуй чарівні світи, виконуй завдання й отримуй бонусні монети.'],
'Star Meadow':['Star Meadow','Sternenwiese','Звёздный луг','Зоряний луг'],'Help the tiny star spirits restore the garden.':['Help the tiny star spirits restore the garden.','Hilf den kleinen Sternengeistern, den Garten wiederherzustellen.','Помоги маленьким звёздным духам восстановить сад.','Допоможи маленьким зоряним духам відновити сад.'],
'Catch the fallen stars':['Catch the fallen stars','Fange die gefallenen Sterne','Поймай упавшие звёзды','Спіймай зорі, що впали'],'Bubble garden':['Bubble garden','Blasengarten','Сад пузырей','Сад бульбашок'],'Meet the little friends':['Meet the little friends','Triff die kleinen Freunde','Познакомься с малышами','Познайомся з малюками'],
'Crystal Lagoon':['Crystal Lagoon','Kristalllagune','Хрустальная лагуна','Кришталева лагуна'],'Find the crystal key hidden beneath the waves.':['Find the crystal key hidden beneath the waves.','Finde den Kristallschlüssel unter den Wellen.','Найди хрустальный ключ, спрятанный под волнами.','Знайди кришталевий ключ, захований під хвилями.'],
'Colorful coral':['Colorful coral','Bunte Korallen','Разноцветные кораллы','Різнокольорові корали'],'Dodge the comets':['Dodge the comets','Weiche den Kometen aus','Уклоняйся от комет','Ухиляйся від комет'],'Remember the pearls':['Remember the pearls','Merke dir die Perlen','Запомни жемчужины','Запам’ятай перлини'],
'Cloud Kingdom':['Cloud Kingdom','Wolkenkönigreich','Облачное королевство','Хмарне королівство'],'Reach the sky castle and awaken its music.':['Reach the sky castle and awaken its music.','Erreiche das Himmelsschloss und erwecke seine Musik.','Доберись до небесного замка и разбуди его музыку.','Дістанься небесного замку й розбуди його музику.'],
'Jump to the clouds':['Jump to the clouds','Springe zu den Wolken','Прыгни к облакам','Стрибай до хмар'],'Dance with the stars':['Dance with the stars','Tanze mit den Sternen','Танцуй со звёздами','Танцюй із зорями'],'Fruit festival':['Fruit festival','Früchtefest','Фруктовый фестиваль','Фруктовий фестиваль'],
'Quest completed':['Quest completed','Quest abgeschlossen','Задание выполнено','Завдання виконано'],'Complete the previous quest first':['Complete the previous quest first','Schließe zuerst die vorherige Quest ab','Сначала выполни предыдущее задание','Спочатку виконай попереднє завдання'],
'Quest complete:':['Quest complete:','Quest abgeschlossen:','Задание выполнено:','Завдання виконано:'],'Starfall':['Starfall','Sternenregen','Звездопад','Зорепад'],'Bubble Pop':['Bubble Pop','Blasen-Pop','Пузырьки','Бульбашки'],'Cute Friends':['Cute Friends','Niedliche Freunde','Милые друзья','Милі друзі'],'Space Dash':['Space Dash','Weltraumflug','Космический рывок','Космічний ривок'],'Magic Memory':['Magic Memory','Magisches Gedächtnis','Волшебная память','Чарівна пам’ять'],'Fruit Rain':['Fruit Rain','Früchteregen','Фруктовый дождь','Фруктовий дощ'],'Hop & Run':['Hop & Run','Hüpf & Lauf','Прыг-скок','Стрибки']
});
"""
i18n.write_text(t)

css=game/'style.css'; c=css.read_text()
if 'CHIBI_ADVENTURE_STYLE_19' not in c:
 c += r"""
/* CHIBI_ADVENTURE_STYLE_19 */
.b5{background:linear-gradient(145deg,#8bdcf4,#6c8ce8);}
.home-menu{grid-template-rows:repeat(3,19vh) 8vh}.big{height:19vh}.gift{height:8vh}
#story{display:block;overflow-y:auto;padding:2vh 2vw 4vh}#storyMap{max-width:1500px;margin:0 auto}
.story-head{display:flex;align-items:center;justify-content:space-between;gap:2vw;padding:1vh 1vw 1.2vh;color:#5a4777}
.story-head b{display:block;font-size:clamp(20px,4vh,34px);color:#7951c7}.story-head small{display:block;font-size:clamp(12px,2.1vh,18px);margin-top:.35vh}.story-head strong{font-size:clamp(17px,3vh,25px);white-space:nowrap}
.story-progress{height:12px;border-radius:20px;background:#e8ddfa;overflow:hidden;margin:0 1vw 1.8vh}.story-progress i{display:block;height:100%;border-radius:20px;background:linear-gradient(90deg,#ff9ecf,#9a8aff,#7bdac4)}
.story-worlds{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.2vw;align-items:stretch}
.story-world{min-width:0;background:linear-gradient(155deg,#fff,var(--world));border:3px solid #fff;border-radius:22px;padding:1.4vh 1vw;box-shadow:0 5px 16px rgba(80,60,130,.13)}
.story-world.locked{filter:saturate(.55);opacity:.72}.world-top{display:flex;align-items:center;gap:.8vw;margin-bottom:1vh}.world-top>span{font-size:clamp(30px,7vh,58px)}.world-top div{min-width:0;flex:1}.world-top b{display:block;font-size:clamp(16px,3.2vh,26px);color:#584477}.world-top small{display:block;font-size:clamp(11px,1.9vh,15px);line-height:1.2;margin-top:.3vh}.world-top strong{font-size:clamp(13px,2.5vh,20px);white-space:nowrap}
.story-quests{display:flex;flex-direction:column;gap:.8vh}.story-quest{width:100%;min-height:8.8vh;display:flex;align-items:center;gap:.7vw;text-align:left;padding:.8vh .7vw;border-radius:14px;background:rgba(255,255,255,.86);border:2px solid #e8ddfa;color:#57476f}.story-quest.available{border-color:#9c85e6;box-shadow:0 2px 0 #d7c8f6}.story-quest.complete{border-color:#70d7ad;background:#edfff6}.story-quest:disabled{opacity:.7}.quest-icon{font-size:clamp(20px,4.2vh,34px);width:2.5vw;min-width:28px;text-align:center}.quest-copy{min-width:0;flex:1}.quest-copy b{display:block;font-size:clamp(12px,2.1vh,18px);line-height:1.15}.quest-copy small{display:block;font-size:clamp(10px,1.65vh,14px);line-height:1.15;margin-top:.35vh}.story-quest>strong{font-size:clamp(11px,1.9vh,15px);white-space:nowrap}
.story-win{padding:1vh 1vw;background:#e9fff4;border:2px solid #78d9b0;border-radius:14px;color:#216b4b}.story-hint{padding:1vh 1vw;background:#fff8df;border:2px solid #ffdc80;border-radius:14px;color:#76551d}
@media(max-width:850px){.story-worlds{grid-template-columns:1fr}.story-world{padding:1vh 2vw}.story-quest{min-height:7vh}.quest-icon{width:7vw}}
@media(max-height:500px){.story-world{padding:.8vh}.story-quest{min-height:9vh}.world-top>span{font-size:6vh}.story-head{padding:.3vh .8vw}.story-progress{margin-bottom:1vh}}
"""
 css.write_text(c)

b=root/'app/build.gradle.kts'; v=b.read_text().replace('versionCode = 9','versionCode = 10').replace('versionName = "1.8"','versionName = "1.9"'); b.write_text(v)
print('Applied Chibi Studio 1.9 Adventure Mode')
