'use strict';
const $=id=>document.getElementById(id);
const words={
ru:['Персонаж','Сцена','Галерея','Имя','Сохранить','Кожа','Волосы','Причёска','Одежда','Обувь','Глаза','Аксессуары','Цвет','Фон','Добавить','Удалить','Загрузить','Новый','Сохранено','Пусто','Очистить','Экспорт PNG','Масштаб','Слой','Платье','Верх','Низ','Очки','Головной убор','Сцена сохранена','Удалить?'],
de:['Figur','Szene','Galerie','Name','Speichern','Haut','Haare','Frisur','Kleidung','Schuhe','Augen','Accessoires','Farbe','Hintergrund','Hinzufügen','Löschen','Laden','Neu','Gespeichert','Leer','Leeren','PNG exportieren','Größe','Ebene','Kleid','Oberteil','Unterteil','Brille','Hut','Szene gespeichert','Löschen?'],
en:['Character','Scene','Gallery','Name','Save','Skin','Hair','Hairstyle','Clothes','Shoes','Eyes','Accessories','Color','Background','Add','Delete','Load','New','Saved','Empty','Clear','Export PNG','Size','Layer','Dress','Top','Bottom','Glasses','Hat','Scene saved','Delete?'],
uk:['Персонаж','Сцена','Галерея','Ім’я','Зберегти','Шкіра','Волосся','Зачіска','Одяг','Взуття','Очі','Аксесуари','Колір','Тло','Додати','Видалити','Завантажити','Новий','Збережено','Порожньо','Очистити','Експорт PNG','Розмір','Шар','Сукня','Верх','Низ','Окуляри','Капелюх','Сцену збережено','Видалити?']};
let lang=localStorage.getItem('chibi.lang')||'',tab=0,cat=0,sel=-1;
const colors=['#171321','#51352e','#965e43','#d99a58','#f4d18a','#fff0d6','#ffffff','#b7b6d5','#e75a83','#a9356d','#f59bc1','#b08aef','#7155c5','#609ee5','#45c4ce','#4ca978','#f4b542','#e9584b'];
const skins=['#ffe2c8','#f4c4a0','#e8aa80','#cb8860','#a96443','#78452f','#523122'];
const bg=[['#e7d8ff','#fff1e1','☁'],['#ffb9d1','#fff1d2','♥'],['#87c9f3','#e3f8ff','☀'],['#263466','#986bb3','★'],['#7ccf9e','#e7f7b7','♧'],['#f7b978','#fce5b5','☀'],['#a7a5d9','#e9d8f6','☾'],['#83d9db','#d6f9ed','≈'],['#c9b5a3','#f4e3d3','✿'],['#9b8cb9','#f6c3d6','✦'],['#d8e6f4','#fffafa','❄'],['#ffdb8d','#f69d9d','✺']];
const defaults=()=>({id:Date.now().toString(36)+Math.random().toString(36).slice(2,7),name:'Chibi',skin:skins[1],hair:colors[1],style:0,top:0,bottom:0,dress:0,shoes:0,eyes:0,acc:0,glasses:0,hat:0,cloth:colors[8],shoe:colors[0],eye:colors[13],accent:colors[10]});
const read=(k,d)=>{try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}};
const write=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v));return true}catch(e){$('status').textContent='Storage error';return false}};
let chars=read('chibi.chars',[]),scenes=read('chibi.scenes',[]),ch=read('chibi.current',defaults()),scene={name:'Scene',bg:0,items:[]};
const t=i=>(words[lang]||words.en)[i];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const saveCurrent=()=>write('chibi.current',ch);
function figure(c){
let h=c.hair,s=c.skin,k=c.cloth,a=c.accent,e=c.eye;
let hairBack=['','<path d="M75 100 Q55 205 82 245 L218 245 Q245 180 225 100Z"/>','<path d="M75 105 Q52 170 65 270 L105 245 195 245 235 270 Q248 160 225 105Z"/>','<path d="M75 95 Q30 100 48 235 L90 220 210 220 252 235 Q270 100 225 95Z"/>'][c.style%4];
let fringe=['M72 120 Q62 50 150 48 Q238 50 228 120 Q204 105 190 82 Q160 119 115 96 Q96 117 72 120Z','M72 120 Q62 50 150 48 Q238 50 228 120 L205 94 Q178 113 155 82 Q130 112 90 98Z','M72 120 Q62 50 150 48 Q238 50 228 120 Q195 90 175 78 Q142 128 72 120Z','M72 120 Q62 50 150 48 Q238 50 228 120 Q205 113 200 93 Q170 115 150 88 Q115 118 72 120Z'][c.style%4];
let dress=c.dress>0, top=c.top%4, bottom=c.bottom%4;
let outfit=dress?'<path d="M111 220 Q150 204 189 220 L207 307 Q150 327 93 307Z" fill="'+k+'"/><path d="M105 281 Q150 294 195 281" fill="none" stroke="'+a+'" stroke-width="8"/>':'<path d="M108 220 Q150 205 192 220 L190 270 Q150 283 110 270Z" fill="'+k+'"/><path d="M110 266 L190 266 L'+(bottom===1?'202 307 98 307':'188 304 112 304')+'Z" fill="'+a+'"/>';
let detail=dress?['','<path d="M115 235 Q150 252 185 235" fill="none" stroke="'+a+'" stroke-width="5"/>','<circle cx="150" cy="248" r="10" fill="'+a+'"/>','<path d="M115 270 L125 300 M150 270 V308 M185 270 L175 300" stroke="'+a+'" stroke-width="4"/>'][c.dress%4]:['','<path d="M125 222 L150 240 175 222" fill="none" stroke="'+a+'" stroke-width="7"/>','<path d="M112 248 H188" stroke="'+a+'" stroke-width="10"/>','<circle cx="150" cy="245" r="10" fill="'+a+'"/>'][top];
return '<g stroke="#46334b" stroke-width="3" stroke-linejoin="round"><g fill="'+h+'">'+hairBack+'</g><path d="M118 290 L143 290 139 351 117 351Z M157 290 L182 290 183 351 161 351Z" fill="'+s+'"/><path d="M115 341 Q130 335 143 343 L144 360 Q126 368 109 360Z M157 343 Q170 335 185 341 L191 360 Q174 368 156 360Z" fill="'+c.shoe+'"/><path d="M111 222 Q95 225 87 259 Q85 275 97 278 Q108 277 116 247 M189 222 Q205 225 213 259 Q215 275 203 278 Q192 277 184 247" fill="'+s+'"/><path d="M132 190 L132 220 Q150 232 168 220 L168 190Z" fill="'+s+'"/>'+outfit+detail+(bottom===2&&!dress?'<path d="M150 274 V304" stroke="'+k+'" stroke-width="5"/>':'')+'<ellipse cx="76" cy="151" rx="13" ry="18" fill="'+s+'"/><ellipse cx="224" cy="151" rx="13" ry="18" fill="'+s+'"/><path d="M75 122 Q75 65 150 65 Q225 65 225 122 L221 161 Q215 207 150 215 Q85 207 79 161Z" fill="'+s+'"/><path d="'+fringe+'" fill="'+h+'"/><g fill="#fff" stroke="#48334b"><ellipse cx="113" cy="151" rx="22" ry="'+(23+c.eyes%4*2)+'"/><ellipse cx="187" cy="151" rx="22" ry="26"/></g><g fill="'+e+'" stroke="none"><ellipse cx="115" cy="155" rx="14" ry="'+(16+c.eyes%4*2)+'"/><ellipse cx="185" cy="155" rx="14" ry="19"/></g><g fill="#302439" stroke="none"><ellipse cx="115" cy="156" rx="7" ry="12"/><ellipse cx="185" cy="156" rx="7" ry="12"/></g><g fill="white" stroke="none"><circle cx="109" cy="145" r="6"/><circle cx="179" cy="145" r="6"/></g><path d="M138 185 Q150 196 162 185" fill="none" stroke-linecap="round"/><g fill="#ed8194" opacity=".55" stroke="none"><ellipse cx="96" cy="180" rx="12" ry="6"/><ellipse cx="204" cy="180" rx="12" ry="6"/></g>'+
(c.acc?'<g fill="'+a+'">'+['','<path d="M185 92 l15 -13 8 15 -17 10Z"/>','<circle cx="196" cy="94" r="11"/>','<path d="M190 80 l6 10 12 1 -9 8 3 12 -12 -7 -10 7 3 -12 -9 -8 12 -1Z"/>'][c.acc%4]+'</g>':'')+
(c.glasses?'<g fill="none" stroke="#49334c" stroke-width="5"><rect x="88" y="132" width="49" height="43" rx="'+(c.glasses===2?23:10)+'"/><rect x="163" y="132" width="49" height="43" rx="'+(c.glasses===2?23:10)+'"/><path d="M137 147 Q150 140 163 147"/></g>':'')+
(c.hat?'<g fill="'+a+'">'+['','<path d="M82 82 Q90 23 150 25 Q210 23 218 82Z"/>','<path d="M85 82 L100 30 200 30 215 82Z"/>','<path d="M82 82 L90 20 130 53 150 12 170 53 210 20 218 82Z"/>'][c.hat%4]+'<path d="M70 82 Q150 65 230 82 L225 94 Q150 81 75 94Z" fill="'+k+'"/></g>':'')+'</g>';
}
function scenery(i){switch(i){
case 2:case 7:return '<path d="M0 270 Q75 250 150 275 T300 270 V400 H0Z" fill="#68b7db"/><path d="M20 305 q30 -12 60 0 M190 330 q30 -12 65 0" fill="none" stroke="#d7f6ff" stroke-width="4"/>';
case 3:case 9:return Array.from({length:8},(_,n)=>'<rect x="'+(n*42-8)+'" y="'+(170+(n%3)*28)+'" width="38" height="160" fill="#44416d"/><path d="M'+(n*42)+' 225 h20 m-20 20 h20 m-20 20 h20" stroke="#f9d991" stroke-width="5"/>').join('');
case 4:return Array.from({length:6},(_,n)=>'<g transform="translate('+(n*60)+' '+(n%2*20)+')"><rect x="-5" y="215" width="10" height="95" fill="#97634c"/><circle cy="205" r="36" fill="#70b87a"/></g>').join('');
case 5:return '<path d="M0 275 L70 180 130 260 210 155 300 270 V340 H0Z" fill="#c58470"/><path d="M0 300 Q80 260 160 300 T300 290 V400 H0Z" fill="#eab77e"/>';
case 8:return '<path d="M20 260 V155 L90 105 160 155 V260Z" fill="#c59b83"/><path d="M10 160 L90 90 170 160Z" fill="#986d69"/><rect x="60" y="180" width="45" height="50" fill="#ffe4ae"/>';
case 10:return '<path d="M0 270 L75 155 135 240 210 135 300 265 V350 H0Z" fill="#b5c9e2"/><path d="M0 300 Q80 260 160 300 T300 290 V400 H0Z" fill="#f8fbff"/>';
default:return '<g fill="#fff" opacity=".65"><ellipse cx="45" cy="95" rx="33" ry="12"/><ellipse cx="235" cy="125" rx="40" ry="13"/></g>';}}
function bgArt(i){let b=bg[i%bg.length];return '<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="'+b[0]+'"/><stop offset="1" stop-color="'+b[1]+'"/></linearGradient></defs><rect width="300" height="400" fill="url(#sky)"/><circle cx="242" cy="66" r="34" fill="#fff4cc" opacity=".8"/><path d="M0 300 Q75 255 150 310 T300 290 V400 H0Z" fill="'+b[0]+'" opacity=".65"/><path d="M0 345 Q90 310 180 350 T300 335 V400 H0Z" fill="'+b[1]+'"/><g fill="#fff" opacity=".65" font-size="25"><text x="25" y="70">'+b[2]+'</text><text x="255" y="180">'+b[2]+'</text></g>'}
function renderStage(){let stage=$('stage');if(tab!==1){stage.innerHTML=bgArt(0)+'<g>'+figure(ch)+'</g>';return;}
stage.innerHTML=bgArt(scene.bg)+scene.items.map((it,i)=>'<g class="sceneChar" data-i="'+i+'" transform="translate('+it.x+' '+it.y+') scale('+it.scale+')">'+figure(it.char)+'</g>').join('');
stage.querySelectorAll('.sceneChar').forEach(g=>{g.addEventListener('pointerdown',e=>{e.preventDefault();sel=+g.dataset.i;let it=scene.items[sel],p=point(e),ox=it.x,oy=it.y;g.setPointerCapture(e.pointerId);g.onpointermove=ev=>{let q=point(ev);it.x=Math.max(-120,Math.min(260,ox+q.x-p.x));it.y=Math.max(-150,Math.min(350,oy+q.y-p.y));g.setAttribute('transform','translate('+it.x+' '+it.y+') scale('+it.scale+')')};g.onpointerup=g.onpointercancel=()=>{g.onpointermove=null;panel()};panel();});});}
function point(e){let p=$('stage').createSVGPoint();p.x=e.clientX;p.y=e.clientY;return p.matrixTransform($('stage').getScreenCTM().inverse())}
function nav(){ $('nav').innerHTML=[0,1,2].map(i=>'<button data-tab="'+i+'" class="'+(tab===i?'active':'')+'">'+t(i)+'</button>').join('');}
const cats=[5,7,6,24,25,26,9,10,11,27,28];
const fields=['skin','style','hair','dress','top','bottom','shoes','eyes','acc','glasses','hat'];
const paletteFields={skin:'skin',style:'hair',hair:'hair',dress:'cloth',top:'cloth',bottom:'accent',shoes:'shoe',eyes:'eye',acc:'accent',glasses:'accent',hat:'accent'};
function panel(){let p=$('panel');if(tab===0){let f=fields[cat],n=cat===0?skins.length:cat===1?4:cat===2?colors.length:4;let isColor=cat===0||cat===2;
p.innerHTML='<label>'+t(3)+'<input id="cname" maxlength="40" value="'+esc(ch.name)+'"></label><div class="tabs">'+cats.map((v,i)=>'<button data-cat="'+i+'" class="'+(cat===i?'active':'')+'">'+t(v)+'</button>').join('')+'</div><div class="choices">'+(isColor?(cat===0?skins:colors).map((v,i)=>'<button aria-label="'+v+'" data-choice="'+i+'" class="swatch '+(ch[f]===v?'active':'')+'" style="background:'+v+'"></button>').join(''):Array.from({length:n},(_,i)=>'<button data-choice="'+i+'" class="'+(ch[f]===i?'active':'')+'">'+(i===0&&cat>=3?'—':i+1)+'</button>').join(''))+'</div>'+
(cat>=3?'<p>'+t(12)+'</p><div class="choices">'+colors.map((v,i)=>'<button data-color="'+i+'" class="swatch '+(ch[paletteFields[f]]===v?'active':'')+'" style="background:'+v+'" aria-label="'+v+'"></button>').join('')+'</div>':'')+
'<div class="actions"><button class="primary" data-act="save">'+t(4)+'</button><button data-act="new">'+t(17)+'</button></div>';
$('cname').oninput=e=>{ch.name=e.target.value;saveCurrent()};}
else if(tab===1){p.innerHTML='<label>'+t(3)+'<input id="sname" maxlength="40" value="'+esc(scene.name)+'"></label><p>'+t(13)+'</p><div class="choices">'+bg.map((b,i)=>'<button data-bg="'+i+'" class="'+(scene.bg===i?'active':'')+'" style="background:linear-gradient('+b[0]+','+b[1]+')">'+b[2]+'</button>').join('')+'</div><div class="actions"><button data-act="add">'+t(14)+' '+t(0)+'</button></div><div class="choices">'+scene.items.map((it,i)=>'<button data-sel="'+i+'" class="'+(sel===i?'active':'')+'">'+esc(it.char.name)+'</button>').join('')+'</div>'+
(sel>=0&&scene.items[sel]?'<label>'+t(22)+' <input id="scale" type="range" min=".35" max="1.5" step=".05" value="'+scene.items[sel].scale+'"></label><div class="actions"><button data-act="remove">'+t(15)+'</button><button data-act="front">'+t(23)+' ↑</button></div>':'')+
'<div class="actions"><button class="primary" data-act="savescene">'+t(4)+'</button><button data-act="export">'+t(21)+'</button><button data-act="clearscene">'+t(20)+'</button></div>';
$('sname').oninput=e=>scene.name=e.target.value;if($('scale'))$('scale').oninput=e=>{scene.items[sel].scale=+e.target.value;renderStage()};}
else {p.innerHTML='<h3>'+t(0)+'</h3>'+list(chars,'char')+'<h3>'+t(1)+'</h3>'+list(scenes,'scene');}}
function list(arr,type){return arr.length?arr.map((v,i)=>'<div class="saved"><span>'+esc(v.name)+'</span><button data-load="'+type+':'+i+'">'+t(16)+'</button><button data-del="'+type+':'+i+'">'+t(15)+'</button></div>').join(''):'<p class="muted">'+t(19)+'</p>'}
function draw(){nav();renderStage();panel()}
function status(i){$('status').textContent=t(i)}
function chooseLang(l){if(!words[l])return;lang=l;localStorage.setItem('chibi.lang',l);$('lang').value=l;$('welcome').classList.add('hidden');$('app').classList.remove('hidden');draw()}
$('lang').onchange=e=>chooseLang(e.target.value);
document.addEventListener('click',e=>{let b=e.target.closest('button');if(!b)return;let d=b.dataset;
if(d.lang){chooseLang(d.lang);return}if(d.tab!==undefined){tab=+d.tab;sel=-1;draw();return}if(d.cat!==undefined){cat=+d.cat;panel();return}
if(d.choice!==undefined){let f=fields[cat],v=+d.choice;ch[f]=cat===0?skins[v]:cat===2?colors[v]:v;if((f==='top'||f==='bottom')&&v>=0)ch.dress=0;saveCurrent();draw();return}
if(d.color!==undefined){ch[paletteFields[fields[cat]]]=colors[+d.color];saveCurrent();draw();return}
if(d.bg!==undefined){scene.bg=+d.bg;draw();return}if(d.sel!==undefined){sel=+d.sel;panel();return}
if(d.load||d.del){let [type,n]=(d.load||d.del).split(':'),arr=type==='char'?chars:scenes;n=+n;if(d.del){if(confirm(t(29))){arr.splice(n,1);write('chibi.'+(type==='char'?'chars':'scenes'),arr);panel()}return}if(type==='char'){ch=JSON.parse(JSON.stringify(arr[n]));saveCurrent();tab=0}else{scene=JSON.parse(JSON.stringify(arr[n]));sel=-1;tab=1}draw();return}
switch(d.act){
case 'save':if(!ch.name.trim())ch.name='Chibi';{let i=chars.findIndex(x=>x.id===ch.id);if(i<0)chars.push({...ch});else chars[i]={...ch};write('chibi.chars',chars);saveCurrent();status(18)}break;
case 'new':ch=defaults();saveCurrent();draw();break;
case 'add':if(!chars.length){status(19);break} {let p=prompt(t(0)+': '+chars.map((x,i)=>(i+1)+' '+x.name).join(', '),'1');if(p===null)break;let c=chars[+p-1];if(c){scene.items.push({char:{...c},x:50,y:80,scale:.65});sel=scene.items.length-1;draw()}}break;
case 'remove':if(sel>=0){scene.items.splice(sel,1);sel=-1;draw()}break;
case 'front':if(sel>=0){let x=scene.items.splice(sel,1)[0];scene.items.push(x);sel=scene.items.length-1;draw()}break;
case 'savescene':{if(!scene.id)scene.id=Date.now().toString(36);let i=scenes.findIndex(x=>x.id===scene.id),copy=JSON.parse(JSON.stringify(scene));if(i<0)scenes.push(copy);else scenes[i]=copy;write('chibi.scenes',scenes);status(28)}break;
case 'clearscene':if(confirm(t(29))){scene={name:'Scene',bg:0,items:[]};sel=-1;draw()}break;
case 'export':exportPNG();break;
}});
function exportPNG(){let svg=$('stage').cloneNode(true);svg.setAttribute('xmlns','http://www.w3.org/2000/svg');svg.setAttribute('width','1200');svg.setAttribute('height','1600');let blob=new Blob([new XMLSerializer().serializeToString(svg)],{type:'image/svg+xml'}),url=URL.createObjectURL(blob),im=new Image();im.onload=()=>{let c=document.createElement('canvas');c.width=1200;c.height=1600;c.getContext('2d').drawImage(im,0,0);URL.revokeObjectURL(url);let a=document.createElement('a');a.download='chibi-scene.png';a.href=c.toDataURL('image/png');a.click()};im.src=url}
window.onBack=()=>{if(tab!==0){tab=0;draw();return true}return false};
if(lang&&words[lang])chooseLang(lang);
