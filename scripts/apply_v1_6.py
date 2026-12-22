from pathlib import Path
import sys
root=Path(sys.argv[1])
game=root/'app/src/main/assets/game'
app=game/'app.js'
s=app.read_text()
if 'CHIBI_DAILY_MISSIONS_16' in s and 'CHIBI_DAILY_TRANSLATIONS_16' in (game/'i18n.js').read_text():
    print('Daily missions 1.6 already applied')
    raise SystemExit(0)
s=s.replace("function renderGames() {\n  ['stars', 'jump', 'memory', 'bubbles', 'mole', 'color', 'dodge', 'rhythm', 'simon', 'basket'].forEach(g => { $('#best-' + g).textContent = S.best[g] ? 'Рекорд: ' + S.best[g] : 'Рекорда пока нет'; });\n}",
"""// CHIBI_DAILY_MISSIONS_16 — daily objectives, persistent progress and achievement rewards.
function dailyState(){
  const day=today();
  if(!S.daily || S.daily.day!==day) S.daily={day,games:[],high:0,coins:0,claimed:false};
  if(!Array.isArray(S.daily.games)) S.daily.games=[];
  if(!S.achievements) S.achievements={};
  if(!S.stats) S.stats={played:0,coins:0,high:0};
  return S.daily;
}
const BADGES=[
{id:'first',name:'First Steps',desc:'Finish your first mini-game',reward:25},
{id:'explorer',name:'Game Explorer',desc:'Try five different mini-games',reward:50},
{id:'score',name:'Score Hunter',desc:'Score 100 points in one game',reward:75},
{id:'collector',name:'Coin Collector',desc:'Earn 500 coins from mini-games',reward:100}
];
function renderDailyMissions(){
  const m=dailyState(),ready=m.games.length>=3&&m.high>=30&&m.coins>=40;
  const pct=(v,n)=>Math.min(100,Math.round(v/n*100));
  $('#dailyMissions').innerHTML='<div class="mission-top"><div><b>🌟 Daily Challenges</b><small>Complete all three and earn 75 bonus coins</small></div><button class="pill" id="btnBadges">🏅 '+BADGES.filter(b=>S.achievements[b.id]).length+'/'+BADGES.length+'</button></div>'+
  '<div class="mission-list">'+
  '<div class="mission"><span>🎮 Play 3 different games</span><b>'+Math.min(3,m.games.length)+'/3</b><div class="meter"><i style="width:'+pct(m.games.length,3)+'%"></i></div></div>'+
  '<div class="mission"><span>⭐ Reach 30 points in one game</span><b>'+Math.min(30,m.high)+'/30</b><div class="meter"><i style="width:'+pct(m.high,30)+'%"></i></div></div>'+
  '<div class="mission"><span>🪙 Earn 40 game coins</span><b>'+Math.min(40,m.coins)+'/40</b><div class="meter"><i style="width:'+pct(m.coins,40)+'%"></i></div></div></div>'+
  '<div class="mission-foot">'+(m.claimed?'✅ Daily reward collected':ready?'<button class="pill hot" id="claimDaily">Claim 75 🪙</button>':'Keep playing to unlock your reward')+'</div>';
  $('#btnBadges').onclick=()=>openBadges();
  const claim=$('#claimDaily');if(claim)claim.onclick=()=>{const q=dailyState();if(q.claimed||!(q.games.length>=3&&q.high>=30&&q.coins>=40))return;q.claimed=true;addCoins(75);save();sfx.win();renderDailyMissions();toast('Daily challenge complete! +75 coins');};
}
function openBadges(){
  const earned=BADGES.filter(b=>S.achievements&&S.achievements[b.id]);
  modal('<h2>🏅 Achievements</h2>'+BADGES.map(b=>'<div class="badge-row"><span>'+(S.achievements&&S.achievements[b.id]?'🏅':'🔒')+'</span><div><b>'+b.name+'</b><small>'+b.desc+'</small></div><strong>+'+b.reward+' 🪙</strong></div>').join('')+'<p>'+earned.length+' of '+BADGES.length+' unlocked</p><div class="row"><button class="pill hot" onclick="closeModal()">Done</button></div>');
}
window.recordGameResult=function(name,score,coins){
  const m=dailyState();if(!m.games.includes(name))m.games.push(name);m.high=Math.max(m.high,score);m.coins+=Math.max(0,coins);
  S.stats.played=(S.stats.played||0)+1;S.stats.coins=(S.stats.coins||0)+Math.max(0,coins);S.stats.high=Math.max(S.stats.high||0,score);
  const conditions={first:S.stats.played>=1,explorer:new Set(m.games).size>=5||Object.keys(S.best||{}).filter(k=>S.best[k]>0).length>=5,score:score>=100,collector:S.stats.coins>=500};
  let bonus=0,unlocked=[];
  BADGES.forEach(b=>{if(conditions[b.id]&&!S.achievements[b.id]){S.achievements[b.id]=true;bonus+=b.reward;unlocked.push(b.name);}});
  if(bonus){S.coins=(S.coins||0)+bonus;toast('Achievement unlocked: '+unlocked.join(', ')+' · +'+bonus+' coins');}
  save();if(screen==='games')renderGames();
};
function renderGames() {
  ['stars', 'jump', 'memory', 'bubbles', 'mole', 'color', 'dodge', 'rhythm', 'simon', 'basket'].forEach(g => { $('#best-' + g).textContent = S.best[g] ? 'Рекорд: ' + S.best[g] : 'Рекорда пока нет'; });
  renderDailyMissions();
}""")
app.write_text(s)
idx=game/'index.html'
h=idx.read_text().replace('<section id="games" class="screen">\n  <div class="game-cards">','<section id="games" class="screen">\n  <div id="dailyMissions"></div>\n  <div class="game-cards">')
idx.write_text(h)
games=game/'games.js'
g=games.read_text()
g=g.replace("    addCoins(coins); save(); if (coins > 0) sfx.coin();","    if (window.recordGameResult) window.recordGameResult(name, score, coins);\n    addCoins(coins); save(); if (coins > 0) sfx.coin();")
games.write_text(g)
css=game/'style.css'
css.write_text(css.read_text()+"""
/* Daily goals and achievement progression */
#games{flex-direction:column;align-items:stretch;justify-content:flex-start;gap:1vh}
#dailyMissions{flex:0 0 auto;margin:1vh 1.5vw 0;padding:1.2vh 1.4vw;background:linear-gradient(110deg,#fff3c9,#f2e7ff 55%,#e0f6ff);border:2px solid #fff;border-radius:18px;color:#55406f;box-shadow:0 4px 14px rgba(90,60,130,.14)}
.mission-top{display:flex;align-items:center;justify-content:space-between;gap:2vw}
.mission-top b{display:block;font-size:2.8vh}.mission-top small{font-size:1.8vh;opacity:.75}
.mission-list{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.2vw;margin-top:.7vh}
.mission{position:relative;font-size:1.9vh;font-weight:800;background:rgba(255,255,255,.72);padding:.6vh .8vw;border-radius:10px}
.mission b{float:right}.meter{height:5px;background:#ded4ed;border-radius:10px;overflow:hidden;margin-top:.5vh}.meter i{display:block;height:100%;background:linear-gradient(90deg,#ff9ecf,#8d7aff);border-radius:10px}
.mission-foot{text-align:right;font-size:1.8vh;font-weight:800;margin-top:.5vh;min-height:2.5vh}
.badge-row{display:flex;align-items:center;gap:2vw;text-align:left;padding:1vh 1vw;margin:.7vh 0;background:#f5efff;border-radius:12px}
.badge-row span{font-size:4vh}.badge-row div{flex:1}.badge-row b,.badge-row small{display:block}.badge-row small{font-size:2.2vh;color:#796b91}
@media(max-height:500px){#dailyMissions{padding:.7vh 1vw}.mission{font-size:1.7vh}.mission-top b{font-size:2.4vh}.mission-top small{font-size:1.5vh}.mission-list{margin-top:.3vh}}
""")
ip=game/'i18n.js'
it=ip.read_text()
if 'CHIBI_DAILY_TRANSLATIONS_16' not in it:
    translations = """/* CHIBI_DAILY_TRANSLATIONS_16 */
Object.assign(WORDS,{
'Daily Challenges':['Daily Challenges','Tägliche Herausforderungen','Ежедневные задания','Щоденні завдання'],
'Complete all three and earn 75 bonus coins':['Complete all three and earn 75 bonus coins','Schließe alle drei ab und erhalte 75 Bonusmünzen','Выполни все три и получи 75 бонусных монет','Виконай усі три й отримай 75 бонусних монет'],
'Play 3 different games':['Play 3 different games','Spiele 3 verschiedene Spiele','Сыграй в 3 разные игры','Зіграй у 3 різні ігри'],
'Reach 30 points in one game':['Reach 30 points in one game','Erreiche 30 Punkte in einem Spiel','Набери 30 очков за одну игру','Набери 30 балів за одну гру'],
'Earn 40 game coins':['Earn 40 game coins','Verdiene 40 Spielmünzen','Заработай 40 игровых монет','Зароби 40 ігрових монет'],
'Claim 75':['Claim 75','75 abholen','Забрать 75','Забрати 75'],
'Daily reward collected':['Daily reward collected','Tagesbelohnung abgeholt','Ежедневная награда получена','Щоденну нагороду отримано'],
'Keep playing to unlock your reward':['Keep playing to unlock your reward','Spiele weiter, um deine Belohnung freizuschalten','Продолжай играть, чтобы открыть награду','Продовжуй грати, щоб відкрити нагороду'],
'Achievements':['Achievements','Erfolge','Достижения','Досягнення'],
'Finish your first mini-game':['Finish your first mini-game','Beende dein erstes Minispiel','Заверши первую мини-игру','Заверши першу мінігру'],
'Try five different mini-games':['Try five different mini-games','Probiere fünf verschiedene Minispiele aus','Попробуй пять разных мини-игр','Спробуй п’ять різних мініігор'],
'Score 100 points in one game':['Score 100 points in one game','Erreiche 100 Punkte in einem Spiel','Набери 100 очков за одну игру','Набери 100 балів за одну гру'],
'Earn 500 coins from mini-games':['Earn 500 coins from mini-games','Verdiene 500 Münzen mit Minispielen','Заработай 500 монет в мини-играх','Зароби 500 монет у мінііграх'],
'First Steps':['First Steps','Erste Schritte','Первые шаги','Перші кроки'],
'Game Explorer':['Game Explorer','Spielentdecker','Исследователь игр','Дослідник ігор'],
'Score Hunter':['Score Hunter','Punktejäger','Охотник за очками','Мисливець за балами'],
'Coin Collector':['Coin Collector','Münzsammler','Коллекционер монет','Колекціонер монет'],
'No record yet':['No record yet','Noch kein Rekord','Рекорда пока нет','Рекорду ще немає']
});
"""
    it=it.replace('function loc(s){',translations+'function loc(s){')
    ip.write_text(it)
b=root/'app/build.gradle.kts'
b.write_text(b.read_text().replace('versionCode = 6','versionCode = 7').replace('versionName = "1.5"','versionName = "1.6"'))
print('Applied Chibi Studio 1.6 daily challenges and achievements')
