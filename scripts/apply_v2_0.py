from pathlib import Path
import re,sys
root=Path(sys.argv[1]); game=root/'app/src/main/assets/game'

def once(path, marker, transform):
    s=path.read_text()
    if marker not in s:
        path.write_text(transform(s))

PET_CODE = r'''const PETS=[
{id:'bunny',name:'Mochi Bunny',emoji:'🐰',cost:0,tag:'Gentle starter friend'},
{id:'cat',name:'Mimi Cat',emoji:'🐱',cost:80,tag:'A curious little explorer'},
{id:'fox',name:'Foxy',emoji:'🦊',cost:120,tag:'A clever forest buddy'},
{id:'dragon',name:'Puff Dragon',emoji:'🐲',cost:160,tag:'A tiny magical guardian'},
{id:'penguin',name:'Pip Penguin',emoji:'🐧',cost:200,tag:'A cheerful ice dancer'},
{id:'unicorn',name:'Lumi Unicorn',emoji:'🦄',cost:250,tag:'A dreamy star companion'}];
function activePet(){return PETS.find(p=>p.id===S.pets.active)||PETS[0];}
function petBond(id){return Math.max(0,S.pets.bond[id]||0);}
function petLevel(id){return Math.floor(petBond(id)/5)+1;}
function renderPets(){
 const pet=activePet(),owned=S.pets.owned;
 $('#petShowcase').innerHTML='<div class="pet-stage"><div class="pet-spark">✦　✧　✦</div><div class="pet-big">'+pet.emoji+'</div><h2>'+pet.name+'</h2><p>'+pet.tag+'</p><div class="pet-bond"><b>💗 '+'Friendship'+' · '+petBond(pet.id)+'/25</b><div><i style="width:'+Math.min(100,petBond(pet.id)/25*100)+'%"></i></div><small>'+'Level'+' '+petLevel(pet.id)+'</small></div><div class="pet-actions"><button class="pill hot" id="petFeed">🍓 '+'Feed · 5 coins'+'</button><button class="pill" id="petPlay">🎾 '+'Play together'+'</button></div><p class="pet-note">'+'Care for your friend to grow your bond!'+'</p></div><div class="pet-collection"><h3>🐾 '+'Your pet collection'+'</h3><div class="pet-grid">'+PETS.map(p=>{const has=owned.includes(p.id),sel=S.pets.active===p.id;return '<button class="pet-card '+(sel?'selected':'')+' '+(has?'owned':'locked')+'" data-pet="'+p.id+'"><span>'+p.emoji+'</span><b>'+p.name+'</b><small>'+(has?(sel?'✓ '+'Selected':'Choose friend'):'🔒 '+p.cost+' 🪙')+'</small></button>';}).join('')+'</div></div>';
 $$('[data-pet]').forEach(b=>b.onclick=()=>{const p=PETS.find(x=>x.id===b.dataset.pet);if(!p)return;if(!owned.includes(p.id)){if(S.coins<p.cost){toast('Not enough coins');sfx.bad();return;}S.coins-=p.cost;owned.push(p.id);S.pets.bond[p.id]=0;}S.pets.active=p.id;save();$('#coinsN').textContent=S.coins;sfx.select();renderPets();renderHome();});
 $('#petFeed').onclick=()=>petCare('feed');$('#petPlay').onclick=()=>petCare('play');
}
function petCare(action){const p=activePet();if(action==='feed'){if(S.coins<5){toast('Not enough coins');sfx.bad();return;}S.coins-=5;$('#coinsN').textContent=S.coins;}S.pets.bond[p.id]=Math.min(25,petBond(p.id)+(action==='feed'?2:1));save();sfx[action==='feed'?'coin':'select']();renderPets();toast(action==='feed'?'Yum! Your friend loved the treat!':'So much fun together!');}
'''

def patch_app(s):
    s=s.replace("  if (!('active' in s.story)) s.story.active = null;", "  if (!('active' in s.story)) s.story.active = null;\n  if (!s.pets || !Array.isArray(s.pets.owned)) s.pets = { owned: ['bunny'], active: 'bunny', bond: { bunny: 0 } };\n  if (!s.pets.owned.includes('bunny')) s.pets.owned.unshift('bunny');\n  if (!s.pets.bond || typeof s.pets.bond !== 'object') s.pets.bond = {};\n  s.pets.owned.forEach(id => { if (!Number.isFinite(s.pets.bond[id])) s.pets.bond[id] = 0; });\n  if (!s.pets.owned.includes(s.pets.active)) s.pets.active = s.pets.owned[0] || 'bunny';")
    s=s.replace("const TITLES = { home: 'Чиби Студия', create: 'Персонаж', studio: 'Студия', games: 'Мини-игры', gacha: 'Гача', story: 'Adventure', play: '' };", "const TITLES = { home: 'Чиби Студия', create: 'Персонаж', studio: 'Студия', games: 'Мини-игры', gacha: 'Гача', story: 'Adventure', pets: 'Pet Friends', play: '' };\n/* CHIBI_PET_COMPANIONS_20 */\n"+PET_CODE)
    s=s.replace("$('#homeName').textContent = curChar().name;", "$('#homeName').textContent = curChar().name;\n  const companion=$('#homePet');if(companion){const p=activePet();companion.innerHTML='<span>'+p.emoji+'</span><small>'+p.name+'</small>';}")
    s=s.replace("({ home: renderHome, create: renderCreate, studio: renderStudio, games: renderGames, gacha: renderGacha, story: renderStory }[name] || (() => {}))();", "({ home: renderHome, create: renderCreate, studio: renderStudio, games: renderGames, gacha: renderGacha, story: renderStory, pets: renderPets }[name] || (() => {}))();")
    s=s.replace('<select id="musicTrack">'+"'+opts+'"+'</select>', '<select id="settingsMusicTrack">'+"'+opts+'"+'</select>')
    s=s.replace("$('#musicTrack').onchange=e=>{S.musicTrack=+e.target.value;save();if(S.music)startMusic();sfx.select();};}", "$('#settingsMusicTrack').onchange=e=>{S.musicTrack=+e.target.value;save();if(S.music)startMusic();syncMusicDock();sfx.select();};}")
    return s

app=game/'app.js'
once(app,'CHIBI_PET_COMPANIONS_20',patch_app)

# Repair duplicate result callbacks left by earlier incremental patch replays.
games=game/'games.js'; g=games.read_text()
callback=re.compile(r'^[ \t]*if \(window\.recordGameResult\) window\.recordGameResult\(name, score, coins\);[ \t]*\n?',re.M)
matches=list(callback.finditer(g))
for match in reversed(matches[1:]): g=g[:match.start()]+g[match.end():]
if 'CHIBI_CALLBACK_DEDUP_20' not in g: g='/* CHIBI_CALLBACK_DEDUP_20 */\n'+g
games.write_text(g)

idx=game/'index.html'; h=idx.read_text()
if 'id="pets"' not in h:
    h=h.replace('<button class="big b5" data-go="story"><span>🗺️</span>Adventure</button>', '<button class="big b5" data-go="story"><span>🗺️</span>Adventure</button>\n    <button class="big b6" data-go="pets"><span>🐾</span>Pet Friends</button>')
    h=h.replace('<div id="homeName" class="name-tag"></div>', '<div id="homeName" class="name-tag"></div><div id="homePet" class="home-pet"></div>')
    h=h.replace('</section>\n<section id="play" class="screen">','</section>\n<section id="pets" class="screen"><div id="petShowcase"></div></section>\n<section id="play" class="screen">')
    idx.write_text(h)

i18n=game/'i18n.js'; t=i18n.read_text()
PET_TRANSLATIONS = r'''/* CHIBI_PET_TRANSLATIONS_20 */
Object.assign(WORDS,{
'Pet Friends':['Pet Friends','Tierfreunde','Питомцы','Улюбленці'],'Mochi Bunny':['Mochi Bunny','Mochi-Häschen','Кролик Моти','Кролик Моті'],'Mimi Cat':['Mimi Cat','Mimi-Katze','Кошечка Мими','Кішечка Мімі'],'Foxy':['Foxy','Foxy','Лисёнок Фокси','Лисеня Фоксі'],'Puff Dragon':['Puff Dragon','Puff-Drache','Дракончик Пафф','Дракончик Пафф'],'Pip Penguin':['Pip Penguin','Pip-Pinguin','Пингвинёнок Пип','Пінгвінчик Піп'],'Lumi Unicorn':['Lumi Unicorn','Lumi-Einhorn','Единорог Люми','Єдиноріг Люмі'],
'Gentle starter friend':['Gentle starter friend','Sanfter erster Freund','Добрый первый друг','Добрий перший друг'],'A curious little explorer':['A curious little explorer','Ein neugieriger kleiner Entdecker','Любознательный исследователь','Допитливий дослідник'],'A clever forest buddy':['A clever forest buddy','Ein cleverer Waldfreund','Умный лесной приятель','Кмітливий лісовий приятель'],'A tiny magical guardian':['A tiny magical guardian','Ein kleiner magischer Beschützer','Маленький волшебный хранитель','Маленький чарівний охоронець'],'A cheerful ice dancer':['A cheerful ice dancer','Ein fröhlicher Eistänzer','Весёлый ледяной танцор','Веселий крижаний танцівник'],'A dreamy star companion':['A dreamy star companion','Ein verträumter Sternenfreund','Мечтательный звёздный друг','Мрійливий зоряний друг'],
'Friendship':['Friendship','Freundschaft','Дружба','Дружба'],'Your pet collection':['Your pet collection','Deine Tiersammlung','Твоя коллекция питомцев','Твоя колекція улюбленців'],'Selected':['Selected','Ausgewählt','Выбран','Обрано'],'Choose friend':['Choose friend','Freund auswählen','Выбрать друга','Обрати друга'],'Feed · 5 coins':['Feed · 5 coins','Füttern · 5 Münzen','Покормить · 5 монет','Погодувати · 5 монет'],'Play together':['Play together','Zusammen spielen','Играть вместе','Гратися разом'],'Care for your friend to grow your bond!':['Care for your friend to grow your bond!','Kümmere dich um deinen Freund und stärke eure Bindung!','Заботься о друге, чтобы укрепить вашу дружбу!','Піклуйся про друга, щоб зміцнити вашу дружбу!'],'Not enough coins':['Not enough coins','Nicht genug Münzen','Недостаточно монет','Недостатньо монет'],'Yum! Your friend loved the treat!':['Yum! Your friend loved the treat!','Lecker! Deinem Freund hat der Snack geschmeckt!','Ням! Твоему другу понравилось угощение!','Ням! Твоєму другові сподобалися ласощі!'],'So much fun together!':['So much fun together!','Zusammen macht es so viel Spaß!','Как весело вместе!','Як весело разом!']
});'''
if 'CHIBI_PET_TRANSLATIONS_20' not in t: t += '\n'+PET_TRANSLATIONS
t=t.replace("\n/* CHIBI_I18N_INITIAL_APPLY_20 */\nif(typeof setLanguage==='function')setLanguage(S.language||'en');\n",'')
t += "\n/* CHIBI_I18N_INITIAL_APPLY_20 */\nif(typeof setLanguage==='function')setLanguage(S.language||'en');\n"
i18n.write_text(t)

css=game/'style.css'; c=css.read_text()
PET_STYLE=r'''
/* CHIBI_PET_STYLE_20 — stronger navigation and companion collection */
#btnBack{width:auto;min-width:105px;height:7.2vh;padding:0 18px;border-radius:18px;background:linear-gradient(180deg,#fff,#eee7ff);border:3px solid #8e6be0;color:#6038b7;font-size:clamp(15px,2.7vh,23px);font-weight:900;box-shadow:0 3px 0 #c4b2f0;white-space:nowrap;line-height:1}
#btnBack:active,#playBack:active,.big:active,.pill:active,.pet-card:active{transform:translateY(2px) scale(.98);filter:brightness(.97)}
.big{font-size:clamp(17px,3.7vh,29px)}.big span{font-size:clamp(28px,6vh,48px)}
.home-menu{grid-template-rows:repeat(3,minmax(0,19vh)) 8vh;gap:1.6vh 1.4vw}.b6{background:linear-gradient(145deg,#ffb5d8,#b58cf5)}
.home-pet{display:flex;align-items:center;justify-content:center;gap:.5vw;margin-top:.7vh;padding:.4vh .8vw;border-radius:18px;background:rgba(255,255,255,.82);color:#7450bd;font-size:clamp(11px,2vh,16px);font-weight:800}.home-pet span{font-size:clamp(22px,4vh,32px)}
#pets{overflow-y:auto;display:none;padding:1.5vh 2vw 3vh}#pets.on{display:block}#petShowcase{max-width:1450px;margin:0 auto;display:grid;grid-template-columns:minmax(260px,.9fr) minmax(0,1.5fr);gap:2vw;align-items:start}
.pet-stage{position:relative;text-align:center;padding:2vh 2vw;border-radius:28px;background:linear-gradient(155deg,#fff1f8,#e9e2ff 58%,#dff8f2);border:3px solid #fff;box-shadow:0 7px 20px rgba(90,65,140,.13);overflow:hidden}.pet-spark{font-size:clamp(18px,3vh,28px);color:#e6a2d1;letter-spacing:1vw}.pet-big{font-size:clamp(90px,20vh,170px);line-height:1.2;filter:drop-shadow(0 7px 4px rgba(90,60,130,.15));animation:petBob 2.8s ease-in-out infinite}@keyframes petBob{0%,100%{transform:translateY(0) rotate(-2deg)}50%{transform:translateY(-9px) rotate(2deg)}}
.pet-stage h2{margin:.5vh 0;font-size:clamp(22px,4.2vh,34px);color:#6847a8}.pet-stage p{font-size:clamp(13px,2.2vh,18px);margin:.5vh 0;color:#78658e}.pet-bond{max-width:360px;margin:1.4vh auto;padding:1vh 1vw;background:rgba(255,255,255,.78);border-radius:16px;color:#6847a8;font-size:clamp(13px,2.2vh,18px)}.pet-bond>div{height:12px;background:#e6d9f6;border-radius:12px;overflow:hidden;margin:.6vh 0}.pet-bond i{display:block;height:100%;background:linear-gradient(90deg,#ff9ecf,#a98aff);border-radius:12px}.pet-bond small{font-size:clamp(11px,1.8vh,15px)}.pet-actions{display:flex;justify-content:center;gap:1vw;flex-wrap:wrap;margin-top:1vh}.pet-actions button{font-size:clamp(13px,2.3vh,18px);min-height:42px}.pet-note{font-size:clamp(12px,1.9vh,16px)!important}
.pet-collection{padding:1.5vh 1vw;border-radius:24px;background:rgba(255,255,255,.72);border:2px solid #e8ddfa}.pet-collection h3{margin:.2vh .5vw 1.2vh;color:#6847a8;font-size:clamp(19px,3.4vh,28px)}.pet-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1vh .8vw}.pet-card{min-width:0;min-height:15vh;padding:1vh .5vw;border:2px solid #e6daf7;border-radius:18px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.35vh;color:#5f4c7c;transition:transform .12s,box-shadow .12s}.pet-card>span{font-size:clamp(34px,7vh,58px)}.pet-card b{font-size:clamp(12px,2.1vh,18px);text-align:center}.pet-card small{font-size:clamp(10px,1.7vh,14px);text-align:center}.pet-card.selected{border:3px solid #9c7ce5;background:#f4efff;box-shadow:0 3px 0 #d9c9f5}.pet-card.locked{background:#f5f2f8;opacity:.82}
.gcard b{font-size:clamp(15px,3.3vh,27px)}.gcard small{font-size:clamp(11px,2.25vh,18px);line-height:1.25}.story-quest .quest-copy b{font-size:clamp(13px,2.2vh,18px)}.story-quest .quest-copy small{font-size:clamp(11px,1.8vh,15px)}
@media(max-width:800px){#petShowcase{grid-template-columns:1fr;gap:1.2vh}.pet-stage{padding:1vh 2vw}.pet-big{font-size:15vh}.pet-grid{grid-template-columns:repeat(3,minmax(0,1fr))}.pet-card{min-height:12vh}}
@media(max-height:500px){#btnBack{height:6.5vh;min-width:90px;font-size:2.4vh}.pet-big{font-size:20vh}.pet-card{min-height:16vh}.pet-stage{padding:.8vh 1vw}}
'''
if 'CHIBI_PET_STYLE_20' not in c: css.write_text(c+'\n'+PET_STYLE)

b=root/'app/build.gradle.kts'; v=b.read_text(); v=re.sub(r'versionCode\s*=\s*\d+', 'versionCode = 11', v); v=re.sub(r'versionName\s*=\s*"[^"]+"', 'versionName = "2.0"', v); b.write_text(v)
print('Applied Chibi Studio 2.0')
