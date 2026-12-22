from pathlib import Path
import sys
root=Path(sys.argv[1])
game=root/'app/src/main/assets/game'
p=game/'games.js'
s=p.read_text()
if 'CHIBI_ARCADE_PACK_15' in s:
    print('Arcade pack 1.5 already applied')
    raise SystemExit(0)
s=s.replace("game = { stars: starsGame, jump: jumpGame, memory: memoryGame }[name](img);",
"""game = { stars: starsGame, jump: jumpGame, memory: memoryGame, bubbles: bubblesGame, mole: moleGame, color: colorGame, dodge: dodgeGame, rhythm: rhythmGame, simon: simonGame, basket: basketGame }[name](img);""")
anchor='  // ---------- Пары ----------'
arc=r"""
  // CHIBI_ARCADE_PACK_15 — seven new mechanics, all offline and canvas-native.
  sfx.bubble=()=>{tone(520,.09,'sine',.04);tone(1040,.12,'triangle',.025,.035);};
  sfx.perfect=()=>[660,880,1100,1320].forEach((f,i)=>tone(f,.18,'sine',.04,i*.045));
  sfx.hit=()=>{tone(180,.13,'sawtooth',.045);tone(110,.2,'triangle',.03,.05);};
  sfx.magic=()=>[784,988,1175,1568].forEach((f,i)=>tone(f,.22,'triangle',.035,i*.055));
  function arcadeBase(kind,img,drawWorld,updateWorld,inputWorld,finishScore,seconds=45){
    let time=seconds,score=0,ended=false,particles=[],combo=0,shake=0,api;
    const finishNow=()=>{if(ended)return;ended=true;finish(kind,score,Math.max(3,Math.floor(score/2)+combo));};
    const burst=(x,y,color='#fff',n=9)=>{for(let i=0;i<n;i++){const a=Math.random()*Math.PI*2,v=70+Math.random()*240;particles.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,t:.55+Math.random()*.5,color,r:4+Math.random()*7});}};
    let hudUpdate;
    const add=(n,x=W/2,y=H/2)=>{score=Math.max(0,score+n);combo=n>0?combo+1:0;burst(x,y,n>0?'#fff1a8':'#ff829c',n>0?12:7);if(n>0)sfx.coin();else{sfx.hit();shake=.2;}if(hudUpdate)hudUpdate();};
    const paintParticles=dt=>{for(let i=particles.length-1;i>=0;i--){const p=particles[i];p.t-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy+=260*dt;if(p.t<=0)particles.splice(i,1);else{ctx.globalAlpha=Math.min(1,p.t*2);ctx.fillStyle=p.color;ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,Math.PI*2);ctx.fill();}}ctx.globalAlpha=1;};
    hudUpdate=()=>{hud.innerHTML='<span>✨ '+score+'</span><span>⏱ '+Math.ceil(time)+'s</span><span>🔥 x'+Math.max(1,combo)+'</span>';};
    hudUpdate();
    api={
      add, finish:finishNow,
      pointerdown(p){window.__chibiArcadeApi=api;inputWorld(p);},
      pointermove(p){window.__chibiArcadeApi=api;if(inputWorld.move)inputWorld.move(p);},
      update(dt){window.__chibiArcadeApi=api;if(ended)return;time-=dt;updateWorld(dt,{add,burst,get score(){return score;},set score(v){score=v;},get time(){return time;},finish:finishNow});for(let i=particles.length-1;i>=0;i--){const p=particles[i];p.t-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy+=220*dt;if(p.t<=0)particles.splice(i,1);}shake=Math.max(0,shake-dt);if(Math.floor(time)!==Math.floor(time+dt))hudUpdate();if(time<=0)finishNow();},
      draw(){ctx.save();if(shake)ctx.translate((Math.random()-.5)*shake*30,(Math.random()-.5)*shake*30);drawWorld({score,time,combo,img,add,burst});ctx.restore();for(const p of particles){ctx.globalAlpha=Math.min(1,p.t*2);ctx.fillStyle=p.color;ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,Math.PI*2);ctx.fill();}ctx.globalAlpha=1;}
    };
    return api;
  }
  function bubblesGame(img){
    const bubbles=[];let spawn=0,miss=0;
    const input=p=>{let i=bubbles.findIndex(b=>Math.hypot(b.x-p.x,b.y-p.y)<b.r+22);if(i>=0){const b=bubbles.splice(i,1)[0];if(b.bad){miss++;sfx.bad();}else{bubblesGame.last=0;window.__chibiArcadeApi.add(b.value,b.x,b.y);sfx.bubble();}}};
    let state;
    state=arcadeBase('bubbles',img,({score,time,combo})=>{const g=ctx.createLinearGradient(0,0,W,H);g.addColorStop(0,'#83d9ff');g.addColorStop(1,'#c7a6ff');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);for(const b of bubbles){const gr=ctx.createRadialGradient(b.x-b.r*.3,b.y-b.r*.35,2,b.x,b.y,b.r);gr.addColorStop(0,'#fff');gr.addColorStop(.25,b.bad?'#ff8b9b':'#b7f4ff');gr.addColorStop(1,b.bad?'#db3d75':'#688be8');ctx.fillStyle=gr;ctx.beginPath();ctx.arc(b.x,b.y,b.r,0,7);ctx.fill();ctx.strokeStyle='rgba(255,255,255,.8)';ctx.lineWidth=5;ctx.stroke();ctx.font='42px sans-serif';ctx.textAlign='center';ctx.fillText(b.bad?'💣':b.value===5?'💎':'⭐',b.x,b.y+14);}ctx.fillStyle='#fff';ctx.font='bold 34px sans-serif';ctx.fillText('POP THE MAGIC BUBBLES',W/2,80);},(dt,api)=>{spawn-=dt;if(spawn<=0){spawn=.35+Math.random()*.45;bubbles.push({x:70+Math.random()*(W-140),y:H+60,r:30+Math.random()*28,vy:100+Math.random()*150,vx:(Math.random()-.5)*55,bad:Math.random()<.14,value:Math.random()<.08?5:1});}for(let i=bubbles.length-1;i>=0;i--){const b=bubbles[i];b.y-=b.vy*dt;b.x+=b.vx*dt;if(b.y<-80){bubbles.splice(i,1);if(!b.bad)miss++;}}if(miss>=8)api.finish();},input);
    return state;
  }
  function moleGame(img){
    let active=-1,clock=0,life=1.05,round=0,miss=0;
    const cells=Array.from({length:9},(_,i)=>({x:310+(i%3)*330,y:230+Math.floor(i/3)*205}));
    return arcadeBase('mole',img,({score,time})=>{ctx.fillStyle='#9de7bd';ctx.fillRect(0,0,W,H);ctx.fillStyle='#70c78f';for(const c of cells){ctx.beginPath();ctx.ellipse(c.x,c.y+42,112,48,0,0,7);ctx.fill();}cells.forEach((c,i)=>{ctx.fillStyle='#7b4a32';ctx.beginPath();ctx.ellipse(c.x,c.y+30,82,42,0,0,7);ctx.fill();if(i===active){ctx.font='112px sans-serif';ctx.textAlign='center';ctx.fillText('🐹',c.x,c.y+30);ctx.font='34px sans-serif';ctx.fillText('✨',c.x+50,c.y-48);}});ctx.fillStyle='#fff';ctx.font='bold 38px sans-serif';ctx.textAlign='center';ctx.fillText('TAP THE LITTLE FRIENDS!',W/2,90);},(dt,api)=>{clock-=dt;life-=dt;if(clock<=0){active=Math.floor(Math.random()*9);clock=.48+Math.random()*.45;life=1.1;}if(life<=0&&active>=0){miss++;active=-1;life=1.1;if(miss>=8)api.finish();}},p=>{const i=cells.findIndex(c=>Math.hypot(c.x-p.x,c.y-p.y)<115);if(i===active){round++;active=-1;life=1.1;stateAdd(1,p.x,p.y);}else if(i>=0){miss++;sfx.bad();}},45);
    function stateAdd(n,x,y){if(window.__chibiArcadeApi)window.__chibiArcadeApi.add(n,x,y);}
  }
  function colorGame(img){
    const palette=['#ff648d','#58c9ff','#a77bff','#ffbf4d','#5bd5a5','#f47bd0'];let target=0,opts=[],hits=0,clock=0;
    function next(){target=Math.floor(Math.random()*palette.length);opts=[target];while(opts.length<4){let n=Math.floor(Math.random()*palette.length);if(!opts.includes(n))opts.push(n);}opts.sort(()=>Math.random()-.5);}
    next();
    let apiRef;
    return arcadeBase('color',img,({score})=>{ctx.fillStyle='#f6eaff';ctx.fillRect(0,0,W,H);ctx.fillStyle='#584276';ctx.textAlign='center';ctx.font='bold 48px sans-serif';ctx.fillText('COLOR QUEST',W/2,100);ctx.font='34px sans-serif';ctx.fillText('Find this color!',W/2,165);ctx.fillStyle=palette[target];ctx.beginPath();ctx.arc(W/2,315,105,0,7);ctx.fill();ctx.strokeStyle='#fff';ctx.lineWidth=12;ctx.stroke();opts.forEach((n,i)=>{const x=210+i*290;ctx.fillStyle=palette[n];ctx.beginPath();ctx.arc(x,565,72,0,7);ctx.fill();ctx.strokeStyle='#fff';ctx.lineWidth=8;ctx.stroke();ctx.fillStyle='#fff';ctx.font='32px sans-serif';ctx.fillText(String(i+1),x,690);});},(dt,api)=>{clock-=dt;if(clock<=0){clock=7;next();}},p=>{const i=opts.findIndex((n,j)=>Math.hypot(210+j*290-p.x,565-p.y)<95);if(i<0)return;if(opts[i]===target){hits++;apiRef.add(3,p.x,p.y);sfx.perfect();}else{apiRef.add(-1,p.x,p.y);sfx.bad();}next();},45);
    // apiRef is assigned by wrapper below via pointer state
  }
  function dodgeGame(img){
    let x=W/2,rocks=[],spawn=0,lives=3,inv=0,dist=0;
    const apiHolder={};
    const game=arcadeBase('dodge',img,({score})=>{const g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'#252b68');g.addColorStop(1,'#8a6acb');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);for(let i=0;i<80;i++){ctx.fillStyle='rgba(255,255,255,.65)';ctx.fillRect((i*173)%W,(i*97+dist*.35)%H,3,3);}ctx.fillStyle='#ffdc78';rocks.forEach(r=>{ctx.font='70px sans-serif';ctx.textAlign='center';ctx.fillText(r.e,r.x,r.y);});ctx.font='92px sans-serif';ctx.fillText('🛸',x,610);ctx.fillStyle='#fff';ctx.font='32px sans-serif';ctx.fillText('DODGE THE METEORS',W/2,70);},(dt,api)=>{apiHolder.api=api;dist+=dt*100;spawn-=dt;inv=Math.max(0,inv-dt);if(spawn<=0){spawn=.35+Math.random()*.45;rocks.push({x:70+Math.random()*(W-140),y:-60,v:240+Math.random()*260,e:Math.random()<.3?'☄️':'🪨'});}rocks.forEach(r=>{r.y+=r.v*dt;if(inv<=0&&Math.hypot(r.x-x,r.y-580)<75){r.hit=true;lives--;inv=1.1;api.add(-1,x,580);if(lives<=0)api.finish();}});rocks=rocks.filter(r=>r.y<H+80&&!r.hit);if(Math.floor(dist/300)!==Math.floor((dist-dt*100)/300))api.add(1,x,580);},p=>{x=Math.max(70,Math.min(W-70,p.x));},45);
    return game;
  }
  function rhythmGame(img){
    const lanes=[250,510,770,1030],notes=[];let spawn=.4,perfect=0,miss=0;
    return arcadeBase('rhythm',img,({score,time})=>{ctx.fillStyle='#29204f';ctx.fillRect(0,0,W,H);lanes.forEach((x,i)=>{ctx.fillStyle=['#ff75a7','#6bd7ff','#b68aff','#ffd36b'][i];ctx.globalAlpha=.22;ctx.fillRect(x-82,0,164,H);ctx.globalAlpha=1;ctx.beginPath();ctx.arc(x,610,68,0,7);ctx.fill();ctx.font='48px sans-serif';ctx.textAlign='center';ctx.fillText(['💗','💧','⭐','🌙'][i],x,627);});ctx.strokeStyle='#fff';ctx.lineWidth=5;ctx.setLineDash([12,12]);ctx.beginPath();ctx.moveTo(100,510);ctx.lineTo(1180,510);ctx.stroke();ctx.setLineDash([]);notes.forEach(n=>{ctx.fillStyle=['#ff75a7','#6bd7ff','#b68aff','#ffd36b'][n.l];ctx.beginPath();ctx.arc(lanes[n.l],n.y,35,0,7);ctx.fill();ctx.strokeStyle='#fff';ctx.lineWidth=5;ctx.stroke();});ctx.fillStyle='#fff';ctx.font='bold 40px sans-serif';ctx.fillText('HIT THE BEAT!',W/2,75);},(dt,api)=>{spawn-=dt;if(spawn<=0){spawn=.5+Math.random()*.35;notes.push({l:Math.floor(Math.random()*4),y:-30,v:360});}for(let i=notes.length-1;i>=0;i--){notes[i].y+=notes[i].v*dt;if(notes[i].y>H){notes.splice(i,1);miss++;if(miss>12)api.finish();}}},p=>{const lane=lanes.reduce((best,x,i)=>Math.abs(x-p.x)<Math.abs(lanes[best]-p.x)?i:best,0);let ix=-1,dist=999;notes.forEach((n,i)=>{if(n.l===lane&&Math.abs(n.y-510)<dist){dist=Math.abs(n.y-510);ix=i;}});if(ix>=0&&dist<115){notes.splice(ix,1);perfect++;apiHolder.api.add(dist<45?4:2,lanes[lane],510);if(dist<45)sfx.perfect();else sfx.tap();}else sfx.bad();},45);
    var apiHolder={api:null};
  }
  function simonGame(img){
    const pads=[{x:430,y:260,c:'#ff709c',e:'🌸'},{x:850,y:260,c:'#65caff',e:'💎'},{x:430,y:520,c:'#9b83ff',e:'⭐'},{x:850,y:520,c:'#ffc65c',e:'🍯'}];let seq=[],input=[],playback=0,playClock=.7,flash=-1,flashT=0,started=false,game;
    function addRound(){seq.push(Math.floor(Math.random()*4));input=[];playback=0;playClock=.7;started=false;flash=-1;}
    addRound();
    game=arcadeBase('simon',img,()=>{ctx.fillStyle='#29234f';ctx.fillRect(0,0,W,H);pads.forEach((p,i)=>{ctx.fillStyle=p.c;ctx.globalAlpha=i===flash?.98:.58;ctx.beginPath();ctx.roundRect(p.x-145,p.y-105,290,210,35);ctx.fill();ctx.globalAlpha=1;ctx.font='90px sans-serif';ctx.textAlign='center';ctx.fillText(p.e,p.x,p.y+28);});ctx.fillStyle='#fff';ctx.font='bold 38px sans-serif';ctx.fillText('REMEMBER THE MAGIC!',W/2,90);ctx.font='28px sans-serif';ctx.fillText('Round '+seq.length,W/2,680);},dt=>{if(!started){playClock-=dt;if(playClock<=0){if(playback<seq.length){flash=seq[playback++];flashT=.28;playClock=.55;}else{started=true;flash=-1;}}}flashT-=dt;if(flashT<=0&&started)flash=-1;},p=>{if(!started)return;const i=pads.findIndex(q=>Math.abs(p.x-q.x)<145&&Math.abs(p.y-q.y)<105);if(i<0)return;flash=i;flashT=.2;if(seq[input.length]===i){input.push(i);sfx.tap();if(input.length===seq.length){game.add(seq.length*2,W/2,350);sfx.perfect();setTimeout(()=>{if(running)addRound();},520);}}else{sfx.bad();game.finish();}},45);
    return game;
  }
  function basketGame(img){
    let x=W/2,fruits=[],spawn=0,caught=0,miss=0;
    const game=arcadeBase('basket',img,({score})=>{const g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'#9be5ff');g.addColorStop(1,'#fff0c8');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);ctx.fillStyle='#83d58e';ctx.fillRect(0,650,W,70);fruits.forEach(f=>{ctx.font='62px sans-serif';ctx.textAlign='center';ctx.fillText(f.bad?'💣':f.e,f.x,f.y);});ctx.font='100px sans-serif';ctx.fillText('🧺',x,665);ctx.fillStyle='#fff';ctx.font='bold 38px sans-serif';ctx.fillText('FRUIT CATCH!',W/2,75);},(dt,api)=>{spawn-=dt;if(spawn<=0){spawn=.42+Math.random()*.48;fruits.push({x:70+Math.random()*(W-140),y:-40,v:180+Math.random()*180,e:['🍎','🍓','🍊','🍇','🍒'][Math.floor(Math.random()*5)],bad:Math.random()<.12});}for(let i=fruits.length-1;i>=0;i--){const f=fruits[i];f.y+=f.v*dt;if(f.y>570&&f.y<690&&Math.abs(f.x-x)<105){fruits.splice(i,1);if(f.bad){api.add(-2,x,620);miss++;}else{caught++;api.add(2,f.x,f.y);}continue;}if(f.y>H){fruits.splice(i,1);if(!f.bad)miss++;}if(miss>=10)api.finish();}},p=>{x=Math.max(100,Math.min(W-100,p.x));},{},45);
    return game;
  }
"""
s=s.replace(anchor,arc+'\n'+anchor)
# Correct the new games to use a shared API in input handlers by passing it in through a stable proxy.
# arcadeBase exposes the active API globally during pointer callbacks.
s=s.replace("pointerdown(p){inputWorld(p);},","pointerdown(p){window.__chibiArcadeApi=api;inputWorld(p);},")
# Fix each input closure to read current API proxy.
s=s.replace("state.add(b.value,b.x,b.y);","window.__chibiArcadeApi.add(b.value,b.x,b.y);")
s=s.replace("function stateAdd(n,x,y){/* score is updated through the bound game API below */ if(window.__chibiMoleAdd)window.__chibiMoleAdd(n,x,y);}","function stateAdd(n,x,y){if(window.__chibiArcadeApi)window.__chibiArcadeApi.add(n,x,y);}")
s=s.replace("let apiRef;","let apiRef;")
s=s.replace("apiRef.add(3,p.x,p.y)","window.__chibiArcadeApi.add(3,p.x,p.y)").replace("apiRef.add(-1,p.x,p.y)","window.__chibiArcadeApi.add(-1,p.x,p.y)")
s=s.replace("apiHolder.api.add(dist<45?4:2,lanes[lane],510);","window.__chibiArcadeApi.add(dist<45?4:2,lanes[lane],510);")
# Simon bridge
s=s.replace("if(window.__simonAward)window.__simonAward();","if(window.__chibiArcadeApi)window.__chibiArcadeApi.add(seq.length*2,W/2,350);")
s=s.replace("if(window.__simonNext)window.__simonNext();","if(window.__simonNext)window.__simonNext();")
s=s.replace("window.__simonNext=()=>{if(api)api.add(seq.length*2,W/2,350);addRound();};window.__simonAward=()=>{};window.__simonFail=()=>{if(api)api.finish();else sfx.bad();};","window.__simonNext=()=>{addRound();};window.__simonAward=()=>{};window.__simonFail=()=>{sfx.bad();if(window.__chibiArcadeApi)window.__chibiArcadeApi.finish();};")
# assign API reference every update tick too
s=s.replace("update(dt){if(ended)return;time-=dt;","update(dt){window.__chibiArcadeApi=api;if(ended)return;time-=dt;")
p.write_text(s)

# Add 7 cards to game menu.
idx=game/'index.html'
h=idx.read_text()
h=h.replace('<button class="gcard g3" data-game="memory"><div class="gicon">🃏</div><b>Пары</b><small>Найди одинаковые карточки как можно быстрее</small><i id="best-memory"></i></button>',
'''<button class="gcard g3" data-game="memory"><div class="gicon">🃏</div><b>Пары</b><small>Найди одинаковые карточки как можно быстрее</small><i id="best-memory"></i></button>
    <button class="gcard g4" data-game="bubbles"><div class="gicon">🫧</div><b>Bubble Pop</b><small>Лопай магические пузыри, избегай бомб</small><i id="best-bubbles"></i></button>
    <button class="gcard g5" data-game="mole"><div class="gicon">🐹</div><b>Милые друзья</b><small>Поймай зверят, пока они не спрятались</small><i id="best-mole"></i></button>
    <button class="gcard g6" data-game="color"><div class="gicon">🎨</div><b>Color Quest</b><small>Найди цвет по образцу на скорость</small><i id="best-color"></i></button>
    <button class="gcard g7" data-game="dodge"><div class="gicon">🛸</div><b>Космический бег</b><small>Уклоняйся от метеоров и собирай звёзды</small><i id="best-dodge"></i></button>
    <button class="gcard g8" data-game="rhythm"><div class="gicon">🎵</div><b>Beat Star</b><small>Попадай в ритм и зарабатывай комбо</small><i id="best-rhythm"></i></button>
    <button class="gcard g9" data-game="simon"><div class="gicon">🔮</div><b>Повтори магию</b><small>Запоминай последовательность огней</small><i id="best-simon"></i></button>
    <button class="gcard g10" data-game="basket"><div class="gicon">🧺</div><b>Фруктовый дождь</b><small>Лови фрукты, не хватай бомбы</small><i id="best-basket"></i></button>''')
idx.write_text(h)
# Update game menu renderer to show records for all 10.
app=game/'app.js'
a=app.read_text().replace("['stars', 'jump', 'memory'].forEach(g =>", "['stars', 'jump', 'memory', 'bubbles', 'mole', 'color', 'dodge', 'rhythm', 'simon', 'basket'].forEach(g =>")
app.write_text(a)
# Responsive ten-game gallery overrides
css=game/'style.css'
css.write_text(css.read_text()+"""
#games{align-items:flex-start;justify-content:flex-start;overflow-y:auto}
.game-cards{width:100%;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:1.4vw;padding:1.5vh 1.5vw}
.gcard{width:100%;min-width:0;height:36vh;padding:2vh 1vw;gap:1vh}
.gcard b{font-size:3.2vh}.gcard small{font-size:2.1vh}.gicon{font-size:8vh}
.g4{background:linear-gradient(#83d9ff,#688be8)}.g5{background:linear-gradient(#5bd5a5,#58a6d9)}
.g6{background:linear-gradient(#58c9ff,#a77bff)}.g7{background:linear-gradient(#252b68,#8a6acb)}
.g8{background:linear-gradient(#ff75a7,#b46bff)}.g9{background:linear-gradient(#9b83ff,#5346a7)}
.g10{background:linear-gradient(#ffb36b,#ff6f91)}
@media(max-height:500px){.gcard{height:42vh}.gcard b{font-size:2.8vh}.gcard small{font-size:1.9vh}}
""")
# Add translations for the new arcade cards and their dynamic record labels.
ip=game/'i18n.js'
it=ip.read_text()
it=it.replace("function loc(s){", """Object.assign(WORDS,{
'Bubble Pop':['Bubble Pop','Blasen-Pop','Bubble Pop','Бульбашки'],
'Лопай магические пузыри, избегай бомб':['Pop magic bubbles, avoid bombs','Lass magische Blasen platzen und weiche Bomben aus','Лопай магические пузыри, избегай бомб','Лускай магічні бульбашки й оминай бомби'],
'Милые друзья':['Cute Friends','Niedliche Freunde','Милые друзья','Милі друзі'],
'Поймай зверят, пока они не спрятались':['Catch the little friends before they hide','Fange die kleinen Freunde, bevor sie sich verstecken','Поймай зверят, пока они не спрятались','Лови звірят, поки вони не сховалися'],
'Color Quest':['Color Quest','Farben-Quest','Цветовой квест','Кольоровий квест'],
'Найди цвет по образцу на скорость':['Find the sample color quickly','Finde schnell die passende Farbe','Найди цвет по образцу на скорость','Швидко знайди колір за зразком'],
'Космический бег':['Space Dash','Weltraum-Ausweichlauf','Космический бег','Космічний забіг'],
'Уклоняйся от метеоров и собирай звёзды':['Dodge meteors and collect stars','Weiche Meteoriten aus und sammle Sterne','Уклоняйся от метеоров и собирай звёзды','Оминай метеори й збирай зорі'],
'Beat Star':['Beat Star','Beat Star','Бит-звезда','Біт-зірка'],
'Попадай в ритм и зарабатывай комбо':['Hit the rhythm and build combos','Triff den Rhythmus und baue Combos auf','Попадай в ритм и зарабатывай комбо','Влучай у ритм і збирай комбо'],
'Повтори магию':['Magic Memory','Magisches Gedächtnis','Повтори магию','Повтори магію'],
'Запоминай последовательность огней':['Remember the sequence of lights','Merke dir die Lichtsequenz','Запоминай последовательность огней','Запам’ятовуй послідовність вогнів'],
'Фруктовый дождь':['Fruit Rain','Früchteregen','Фруктовый дождь','Фруктовий дощ'],
'Лови фрукты, не хватай бомбы':['Catch fruit and avoid bombs','Fange Früchte und meide Bomben','Лови фрукты, не хватай бомбы','Лови фрукти й уникай бомб'],
'Рекорда пока нет':['No record yet','Noch kein Rekord','Рекорда пока нет','Рекорду ще немає'],
'Рекорд:':['Best:','Rekord:','Рекорд:','Рекорд:']
});
function loc(s){""")
ip.write_text(it)
# Bump version.
b=root/'app/build.gradle.kts'
bs=b.read_text().replace('versionCode = 5','versionCode = 6').replace('versionName = "1.4"','versionName = "1.5"')
b.write_text(bs)
print('Applied Chibi Studio 1.5 arcade pack')
