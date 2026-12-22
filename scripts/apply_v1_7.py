from pathlib import Path
import sys
root=Path(sys.argv[1])
game=root/'app/src/main/assets/game'
app=game/'app.js'
s=app.read_text()
if 'CHIBI_LEVEL_XP_17' in s:
    print('Level progression 1.7 already applied')
    raise SystemExit(0)
s=s.replace("  if(!S.stats) S.stats={played:0,coins:0,high:0};","  if(!S.stats) S.stats={played:0,coins:0,high:0,xp:0};\n  if(typeof S.stats.xp!=='number') S.stats.xp=0;")
s=s.replace("""  $('#dailyMissions').innerHTML='<div class="mission-top">""","""  const xp=S.stats.xp||0,level=Math.floor(xp/250)+1,into=xp%250;
  $('#dailyMissions').innerHTML='<div class="mission-top">""")
s=s.replace("""'</div>'+
  '<div class="mission-list">'+""","""'</div>'+
  '<div class="level-line"><b>LV '+level+'</b><span>'+into+'/250 XP</span><div class="level-meter"><i style="width:'+Math.round(into/250*100)+'%"></i></div></div>'+
  '<div class="mission-list">'+""")
s=s.replace("  S.stats.played=(S.stats.played||0)+1;S.stats.coins=(S.stats.coins||0)+Math.max(0,coins);S.stats.high=Math.max(S.stats.high||0,score);",
"  S.stats.played=(S.stats.played||0)+1;S.stats.coins=(S.stats.coins||0)+Math.max(0,coins);S.stats.high=Math.max(S.stats.high||0,score);\n  const oldLevel=Math.floor((S.stats.xp||0)/250)+1;S.stats.xp=(S.stats.xp||0)+Math.max(15,Math.floor(score)+Math.floor(Math.max(0,coins)/2));const newLevel=Math.floor(S.stats.xp/250)+1;")
s=s.replace("  let bonus=0,unlocked=[];","  let bonus=0,unlocked=[];if(newLevel>oldLevel){const levelBonus=(newLevel-oldLevel)*50;bonus+=levelBonus;unlocked.push('Level '+newLevel);}")
s=s.replace("// CHIBI_DAILY_MISSIONS_16 — daily objectives, persistent progress and achievement rewards.","// CHIBI_DAILY_MISSIONS_16 — daily objectives, persistent progress and achievement rewards.\n// CHIBI_LEVEL_XP_17 — persistent XP, levels and level-up coin rewards.")
app.write_text(s)
# Arcade combo multiplier, continuous touch steering, and new-record sound.
games=game/'games.js'
g=games.read_text()
g=g.replace("const add=(n,x=W/2,y=H/2)=>{score=Math.max(0,score+n);combo=n>0?combo+1:0;burst(x,y,n>0?'#fff1a8':'#ff829c',n>0?12:7);if(n>0)sfx.coin();else{sfx.hit();shake=.2;}if(hudUpdate)hudUpdate();};",
"""const add=(n,x=W/2,y=H/2)=>{if(n>0){combo++;const mult=combo>=10?3:combo>=5?2:1;score+=n*mult;if(combo===5||combo===10)sfx.magic();}else{score=Math.max(0,score+n);combo=0;}burst(x,y,n>0?'#fff1a8':'#ff829c',n>0?12:7);if(n>0)sfx.coin();else{sfx.hit();shake=.2;}if(hudUpdate)hudUpdate();};""")
g=g.replace("'🔥 x'+Math.max(1,combo)","'🔥 '+combo+' · x'+(combo>=10?3:combo>=5?2:1)")
g=g.replace("},p=>{x=Math.max(70,Math.min(W-70,p.x));},45);",
"},Object.assign(p=>{x=Math.max(70,Math.min(W-70,p.x));},{move:p=>{x=Math.max(70,Math.min(W-70,p.x));}}),45);")
g=g.replace("},p=>{x=Math.max(100,Math.min(W-100,p.x));},{},45);",
"},Object.assign(p=>{x=Math.max(100,Math.min(W-100,p.x));},{move:p=>{x=Math.max(100,Math.min(W-100,p.x));}}),{},45);")
g=g.replace("    if (rec) S.best[name] = score;\n    if (window.recordGameResult)",
"    if (rec) S.best[name] = score;\n    if (rec && score > 0) sfx.win();\n    if (window.recordGameResult)")
games.write_text(g)
# Better translation matching: allow labels with emoji prefixes.
ip=game/'i18n.js'
it=ip.read_text()
old="function loc(s){const i=({en:0,de:1,ru:2,uk:3})[S.language]??0;const t=s.trim();let key=WORDS[t]?t:Object.keys(WORDS).find(k=>t.startsWith(WORDS[k][0])||t.startsWith(WORDS[k][1])||t.startsWith(WORDS[k][2])||t.startsWith(WORDS[k][3]));if(!key)key=Object.keys(WORDS).find(k=>t.startsWith(k));if(!key)return s;const variants=WORDS[key],from=variants.find(v=>t.startsWith(v));if(!from)return s;return s.replace(from,variants[i]);}"
new="function loc(s){const i=({en:0,de:1,ru:2,uk:3})[S.language]??0;const t=s.trim();let key=WORDS[t]?t:Object.keys(WORDS).find(k=>WORDS[k].some(v=>t.includes(v)));if(!key)return s;const variants=WORDS[key],from=variants.find(v=>t.includes(v));if(!from)return s;return s.replace(from,variants[i]);}"
it=it.replace(old,new)
if 'CHIBI_LEVEL_TRANSLATIONS_17' not in it:
    it=it.replace('function loc(s){',"""/* CHIBI_LEVEL_TRANSLATIONS_17 */
Object.assign(WORDS,{
'Level':['Level','Level','Уровень','Рівень'],
'Level up!':['Level up!','Levelaufstieg!','Новый уровень!','Новий рівень!'],
'Daily challenge complete!':['Daily challenge complete!','Tagesherausforderung abgeschlossen!','Ежедневное задание выполнено!','Щоденне завдання виконано!']
});
function loc(s){""")
ip.write_text(it)
css=game/'style.css'
css.write_text(css.read_text()+"""
/* XP and level progress */
.level-line{display:grid;grid-template-columns:auto auto 1fr;align-items:center;gap:1vw;margin:.6vh 0;padding:.4vh .8vw;background:rgba(255,255,255,.62);border-radius:9px;font-size:1.8vh;font-weight:900}
.level-line b{color:#7a4fd8;font-size:2.1vh}.level-line span{text-align:right}
.level-meter{height:7px;background:#ded4ed;border-radius:10px;overflow:hidden}.level-meter i{display:block;height:100%;background:linear-gradient(90deg,#ffbd59,#ff7ab6,#8d7aff);border-radius:10px}
""")
b=root/'app/build.gradle.kts'
b.write_text(b.read_text().replace('versionCode = 7','versionCode = 8').replace('versionName = "1.6"','versionName = "1.7"'))
print('Applied Chibi Studio 1.7 levels, combo multipliers and touch steering')
