from pathlib import Path
import re,sys
root=Path(sys.argv[1]); game=root/'app/src/main/assets/game'
app=game/'app.js'; s=app.read_text()
if 'CHIBI_ROOM_DECORATOR_22' not in s:
    s=s.replace("  if (!s.pets.owned.includes(s.pets.active)) s.pets.active = s.pets.owned[0] || 'bunny';",
"""  if (!s.pets.owned.includes(s.pets.active)) s.pets.active = s.pets.owned[0] || 'bunny';
  if(!s.room || typeof s.room!=='object') s.room={wall:'pink',floor:'wood',items:[],selected:-1};
  if(!Array.isArray(s.room.items))s.room.items=[];
  if(!['pink','lavender','mint','night'].includes(s.room.wall))s.room.wall='pink';
  if(!['wood','cloud','tile'].includes(s.room.floor))s.room.floor='wood';
  s.room.items=s.room.items.filter(x=>x&&typeof x.id==='string'&&Number.isFinite(x.x)&&Number.isFinite(x.y)).slice(0,12);
  if(!Number.isInteger(s.room.selected)||s.room.selected<0||s.room.selected>=s.room.items.length)s.room.selected=-1;""")
    s=s.replace("const TITLES = { home: 'Чиби Студия', create: 'Персонаж', studio: 'Студия', games: 'Мини-игры', gacha: 'Гача', story: 'Adventure', pets: 'Pet Friends', play: '' };",
"""const TITLES = { home: 'Чиби Студия', create: 'Персонаж', studio: 'Студия', games: 'Мини-игры', gacha: 'Гача', story: 'Adventure', pets: 'Pet Friends', room: 'My Room', play: '' };
/* CHIBI_ROOM_DECORATOR_22 */
const ROOM_ITEMS=[
{id:'bed',name:'Cozy bed',emoji:'🛏️',cost:0},{id:'sofa',name:'Cloud sofa',emoji:'🛋️',cost:35},{id:'plant',name:'Little plant',emoji:'🪴',cost:20},{id:'lamp',name:'Star lamp',emoji:'🪔',cost:25},
{id:'shelf',name:'Book shelf',emoji:'📚',cost:30},{id:'teddy',name:'Teddy bear',emoji:'🧸',cost:25},{id:'table',name:'Tea table',emoji:'🫖',cost:30},{id:'rug',name:'Fluffy rug',emoji:'🟣',cost:20},
{id:'window',name:'Dream window',emoji:'🪟',cost:40},{id:'flower',name:'Flower vase',emoji:'💐',cost:20},{id:'piano',name:'Mini piano',emoji:'🎹',cost:65},{id:'cake',name:'Sweet cake',emoji:'🎂',cost:35}
];
const ROOM_WALLS=[{id:'pink',name:'Pink dreams',color:'#ffd8eb'},{id:'lavender',name:'Lavender',color:'#dcd1ff'},{id:'mint',name:'Mint',color:'#c9f0df'},{id:'night',name:'Starry night',color:'#35305f'}];
const ROOM_FLOORS=[{id:'wood',name:'Warm wood',color:'#c99770'},{id:'cloud',name:'Soft cloud',color:'#e9e3fa'},{id:'tile',name:'Pastel tile',color:'#9bc9d4'}];
function renderRoom(){
 const r=S.room,selected=r.items[r.selected];
 const wall=ROOM_WALLS.find(x=>x.id===r.wall)||ROOM_WALLS[0],floor=ROOM_FLOORS.find(x=>x.id===r.floor)||ROOM_FLOORS[0];
 $('#roomContent').innerHTML='<div class="room-preview"><div class="room-wall" style="--wall:'+wall.color+'"><div class="room-window">☁️</div><div class="room-shelf">✦　✧　✦</div>'+r.items.map((it,i)=>'<button class="room-object '+(i===r.selected?'selected':'')+'" data-room-item="'+i+'" style="left:'+it.x+'%;top:'+it.y+'%;z-index:'+(10+i)+'" aria-label="'+it.name+'">'+ROOM_ITEMS.find(x=>x.id===it.id).emoji+'</button>').join('')+'<div class="room-character">'+charSVG(curChar(),'head')+'</div></div><div class="room-floor" style="--floor:'+floor.color+'"></div></div><div class="room-tools"><div class="room-panel"><h3>🎨 Wall colors</h3><div class="room-swatches">'+ROOM_WALLS.map(x=>'<button class="room-swatch '+(r.wall===x.id?'on':'')+'" data-wall="'+x.id+'" style="background:'+x.color+'" title="'+x.name+'"></button>').join('')+'</div><h3>🪵 Floor</h3><div class="room-swatches">'+ROOM_FLOORS.map(x=>'<button class="room-choice '+(r.floor===x.id?'on':'')+'" data-floor="'+x.id+'">'+x.name+'</button>').join('')+'</div><h3>🪄 Move selected</h3><div class="room-move"><button class="pill" data-move="left">←</button><button class="pill" data-move="up">↑</button><button class="pill" data-move="down">↓</button><button class="pill" data-move="right">→</button><button class="pill" data-move="delete">🗑</button></div><small class="room-hint">Select a furniture item, then use arrows to move it. Up to 12 items.</small></div><div class="room-panel"><h3>🛍️ Furniture shop</h3><div class="room-shop">'+ROOM_ITEMS.map(x=>{const owned=x.cost===0||!!S.roomOwned?.includes(x.id);return '<button class="room-buy '+(owned?'owned':'')+'" data-buy="'+x.id+'"><span>'+x.emoji+'</span><b>'+x.name+'</b><small>'+(owned?'Owned':x.cost+' 🪙')+'</small></button>';}).join('')+'</div></div></div>';
 $$('#roomContent [data-wall]').forEach(b=>b.onclick=()=>{r.wall=b.dataset.wall;save();renderRoom();});
 $$('#roomContent [data-floor]').forEach(b=>b.onclick=()=>{r.floor=b.dataset.floor;save();renderRoom();});
 $$('#roomContent [data-room-item]').forEach(b=>b.onclick=()=>{r.selected=+b.dataset.roomItem;save();renderRoom();});
 $$('#roomContent [data-move]').forEach(b=>b.onclick=()=>{const it=r.items[r.selected];if(!it){toast('Select furniture first');return;}const d=b.dataset.move;if(d==='delete'){r.items.splice(r.selected,1);r.selected=-1;}else{const delta={left:[-5,0],right:[5,0],up:[0,-5],down:[0,5]}[d];it.x=Math.max(3,Math.min(92,it.x+delta[0]));it.y=Math.max(5,Math.min(85,it.y+delta[1]));}save();renderRoom();});
 $$('#roomContent [data-buy]').forEach(b=>b.onclick=()=>{const item=ROOM_ITEMS.find(x=>x.id===b.dataset.buy);if(!item)return;if(r.items.some(x=>x.id===item.id)){const idx=r.items.findIndex(x=>x.id===item.id);r.selected=idx;toast('Already placed in your room');renderRoom();return;}if(r.items.length>=12){toast('Room is full · 12 items maximum');return;}if(item.cost>0&&!(S.roomOwned||[]).includes(item.id)){if(S.coins<item.cost){toast('Not enough coins');return;}S.coins-=item.cost;if(!Array.isArray(S.roomOwned))S.roomOwned=[];S.roomOwned.push(item.id);$('#coinsN').textContent=S.coins;}r.items.push({id:item.id,x:15+(r.items.length%4)*22,y:22+Math.floor(r.items.length/4)*24});r.selected=r.items.length-1;save();sfx.coin();renderRoom();});
}
""")
    s=s.replace("pets: renderPets }[name]", "pets: renderPets, room: renderRoom }[name]")
app.write_text(s)
idx=game/'index.html'; h=idx.read_text()
if 'id="room"' not in h:
    h=h.replace('<button class="big b6" data-go="pets"><span>🐾</span>Pet Friends</button>', '<button class="big b6" data-go="pets"><span>🐾</span>Pet Friends</button>\\n    <button class="big b7" data-go="room"><span>🏡</span>My Room</button>')
    h=h.replace('<section id="pets" class="screen"><div id="petShowcase"></div></section>', '<section id="pets" class="screen"><div id="petShowcase"></div></section>\\n<section id="room" class="screen"><div id="roomContent"></div></section>')
idx.write_text(h)
css=game/'style.css'; c=css.read_text()
if 'CHIBI_ROOM_STYLE_22' not in c:
 c+=r"""
/* CHIBI_ROOM_STYLE_22 */
.b7{background:linear-gradient(145deg,#8fe3d2,#55b9b5)}
.home-menu{grid-template-rows:repeat(4,minmax(0,15vh)) 7vh;gap:1vh 1.2vw}.big{height:15vh;font-size:clamp(15px,3vh,24px)}.big span{font-size:clamp(25px,5vh,40px)}.gift{height:7vh;font-size:clamp(13px,2.4vh,20px)}
#room{display:none;overflow-y:auto;padding:1vh 1.5vw 2vh}#room.on{display:block}#roomContent{max-width:1500px;margin:0 auto;display:grid;grid-template-columns:minmax(0,1.35fr) minmax(290px,1fr);gap:1.2vw;align-items:start}
.room-preview{height:65vh;min-height:290px;position:relative;border:5px solid white;border-radius:22px;overflow:hidden;box-shadow:0 6px 20px #7455a533;background:#fff}.room-wall{position:absolute;inset:0 0 25% 0;background:var(--wall);background-image:radial-gradient(circle,#ffffff55 2px,transparent 3px);background-size:35px 35px}.room-window{position:absolute;left:8%;top:10%;width:20%;height:33%;border:8px solid white;border-radius:15px;background:linear-gradient(#9bdcff 0 55%,#c9f5d6 56%);display:grid;place-items:center;font-size:clamp(25px,6vh,60px);box-shadow:0 4px 8px #6b548833}.room-shelf{position:absolute;right:8%;top:12%;width:25%;height:10%;border-radius:8px;background:#ad805e;color:#ffe9a8;text-align:center;padding:1vh;font-size:clamp(12px,2.5vh,24px)}.room-floor{position:absolute;left:0;right:0;bottom:0;height:25%;background:var(--floor);background-image:repeating-linear-gradient(90deg,transparent 0 9%,#ffffff22 9.2% 9.5%)}.room-object{position:absolute;transform:translate(-50%,-50%);background:transparent;border:2px solid transparent;border-radius:14px;padding:0;font-size:clamp(30px,8vh,76px);filter:drop-shadow(0 5px 3px #45334a44);min-width:45px;min-height:45px}.room-object.selected{border-color:#ff5eae;background:#ffffff66;outline:3px solid #fff}.room-character{position:absolute;left:47%;bottom:-2%;width:17%;height:55%;pointer-events:none;filter:drop-shadow(0 4px 5px #4c326655)}.room-character svg{height:100%;width:100%}.room-tools{display:flex;flex-direction:column;gap:1vh;max-height:68vh;overflow-y:auto}.room-panel{background:#ffffffdb;border:2px solid #dfd2f7;border-radius:18px;padding:1vh 1vw}.room-panel h3{margin:.4vh 0 .8vh;color:#704bb5;font-size:clamp(14px,2.5vh,21px)}.room-swatches,.room-move{display:flex;gap:7px;flex-wrap:wrap;margin-bottom:1vh}.room-swatch{width:38px;height:38px;border-radius:50%;border:3px solid white;box-shadow:0 0 0 1px #bca9db}.room-swatch.on{outline:3px solid #875bd1}.room-choice{padding:7px 10px;border-radius:12px;background:#f0e9ff;font-weight:800;font-size:clamp(11px,1.9vh,15px)}.room-choice.on{background:#8c68d0;color:white}.room-move .pill{height:38px;min-height:38px;padding:0 13px;font-size:20px}.room-hint{font-size:clamp(10px,1.7vh,14px);color:#79698d}.room-shop{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px}.room-buy{min-width:0;min-height:75px;border-radius:13px;border:2px solid #e8def8;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;padding:4px}.room-buy span{font-size:clamp(24px,4.5vh,38px)}.room-buy b{font-size:clamp(10px,1.6vh,13px);text-align:center}.room-buy small{font-size:clamp(10px,1.5vh,12px);color:#8155bd}.room-buy.owned{background:#f0fff8;border-color:#a6dfc3}
@media(max-width:800px){#roomContent{grid-template-columns:1fr}.room-preview{height:48vh;min-height:230px}.room-tools{max-height:none;overflow:visible}.room-shop{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(max-height:500px){.home-menu{grid-template-rows:repeat(4,13vh) 6vh}.big{height:13vh}.gift{height:6vh}.room-preview{height:60vh}.room-object{font-size:7vh}}
"""
css.write_text(c)
i=game/'i18n.js'; t=i.read_text()
if 'CHIBI_ROOM_TRANSLATIONS_22' not in t:
 t+=r"""
/* CHIBI_ROOM_TRANSLATIONS_22 */
Object.assign(WORDS,{
'My Room':['My Room','Mein Zimmer','Моя комната','Моя кімната'],'Cozy bed':['Cozy bed','Gemütliches Bett','Уютная кровать','Затишне ліжко'],'Cloud sofa':['Cloud sofa','Wolkensofa','Диван-облачко','Хмаринковий диван'],'Little plant':['Little plant','Kleine Pflanze','Маленькое растение','Маленька рослина'],'Star lamp':['Star lamp','Sternenlampe','Звёздная лампа','Зоряна лампа'],'Book shelf':['Book shelf','Bücherregal','Книжная полка','Книжкова полиця'],'Teddy bear':['Teddy bear','Teddybär','Плюшевый мишка','Плюшевий ведмедик'],'Tea table':['Tea table','Teetisch','Чайный столик','Чайний столик'],'Fluffy rug':['Fluffy rug','Flauschiger Teppich','Пушистый ковёр','Пухнастий килим'],'Dream window':['Dream window','Traumfenster','Волшебное окно','Чарівне вікно'],'Flower vase':['Flower vase','Blumenvase','Ваза с цветами','Ваза з квітами'],'Mini piano':['Mini piano','Mini-Klavier','Мини-пианино','Мініпіаніно'],'Sweet cake':['Sweet cake','Süße Torte','Сладкий тортик','Солодкий тортик'],
'Pink dreams':['Pink dreams','Rosa Träume','Розовые мечты','Рожеві мрії'],'Lavender':['Lavender','Lavendel','Лаванда','Лаванда'],'Mint':['Mint','Minze','Мята','М\'ята'],'Starry night':['Starry night','Sternennacht','Звёздная ночь','Зоряна ніч'],'Warm wood':['Warm wood','Warmes Holz','Тёплое дерево','Тепле дерево'],'Soft cloud':['Soft cloud','Weiche Wolke','Мягкое облако','М\'яка хмаринка'],'Pastel tile':['Pastel tile','Pastellfliesen','Пастельная плитка','Пастельна плитка'],
'Wall colors':['Wall colors','Wandfarben','Цвет стен','Кольори стін'],'Floor':['Floor','Boden','Пол','Підлога'],'Move selected':['Move selected','Ausgewähltes bewegen','Переместить выбранное','Перемістити вибране'],'Furniture shop':['Furniture shop','Möbelgeschäft','Магазин мебели','Магазин меблів'],'Owned':['Owned','Im Besitz','Куплено','Придбано'],'Select furniture first':['Select furniture first','Wähle zuerst ein Möbelstück','Сначала выбери мебель','Спочатку вибери меблі'],'Already placed in your room':['Already placed in your room','Bereits im Zimmer platziert','Уже стоит в комнате','Уже розміщено в кімнаті'],'Room is full · 12 items maximum':['Room is full · 12 items maximum','Zimmer voll · maximal 12 Gegenstände','Комната заполнена · максимум 12 предметов','Кімната заповнена · максимум 12 предметів']
});
"""
i.write_text(t)
b=root/'app/build.gradle.kts'; v=b.read_text(); v=re.sub(r'versionCode\s*=\s*\d+','versionCode = 13',v); v=re.sub(r'versionName\s*=\s*"[^"]+"','versionName = "2.2"',v); b.write_text(v)
print('Applied Chibi Studio 2.2')
