from pathlib import Path
import re,sys
root=Path(sys.argv[1]); game=root/'app/src/main/assets/game'
app=game/'app.js'; s=app.read_text(encoding='utf-8')
if 'CHIBI_LOGIN_REWARDS_23' not in s:
    anchor="  if(!s.room || typeof s.room!=='object') s.room={wall:'pink',floor:'wood',items:[],selected:-1};"
    if anchor not in s: raise SystemExit('room migration anchor missing')
    s=s.replace(anchor,"  if(!s.loginReward || typeof s.loginReward!=='object') s.loginReward={lastClaim:'',streak:0};\n"+anchor,1)
    old="const TITLES = { home: 'Чиби Студия', create: 'Персонаж', studio: 'Студия', games: 'Мини-игры', gacha: 'Гача', story: 'Adventure', pets: 'Pet Friends', room: 'My Room', play: '' };"
    if old not in s: raise SystemExit('title anchor missing')
    s=s.replace(old,old.replace("play: ''","rewards: 'Daily Rewards', play: ''"),1)
    block=r'''/* CHIBI_LOGIN_REWARDS_23 */
const LOGIN_REWARD_COINS=[25,35,45,60,75,90,150];
function loginDayGap(a,b){if(!a||!b)return 999;const x=a.split('-').map(Number),y=b.split('-').map(Number);return Math.round((new Date(y[0],y[1]-1,y[2])-new Date(x[0],x[1]-1,x[2]))/86400000);}
function loginRewardNextStreak(){const q=S.loginReward||{lastClaim:'',streak:0};if(q.lastClaim===today())return Math.max(1,Math.min(7,q.streak||1));return loginDayGap(q.lastClaim,today())===1?((q.streak||0)%7)+1:1;}
function renderRewards(){
 const q=S.loginReward||(S.loginReward={lastClaim:'',streak:0}),claimed=q.lastClaim===today(),next=loginRewardNextStreak();
 const days=LOGIN_REWARD_COINS.map((coins,i)=>{const n=i+1,done=claimed?(n<=q.streak):n<next,active=!claimed&&n===next;return '<div class="login-day '+(done?'done':active?'active':'')+'"><span>'+(done?'✓':n===7?'👑':'🎁')+'</span><b>Day '+n+'</b><strong>+'+coins+'</strong><small>🪙 coins</small></div>';}).join('');
 $('#rewardsContent').innerHTML='<div class="rewards-hero"><div class="rewards-spark">✦　✧　✦</div><div class="rewards-hero-icon">🎁</div><h2>Daily Login Rewards</h2><p>Come back every day to build your streak and collect bigger gifts.</p><div class="streak-count">🔥 '+(q.streak||0)+' day streak</div></div><div class="login-calendar">'+days+'</div><div class="rewards-claim"><div><b>'+(claimed?'Already collected today!':'Today’s reward')+'</b><small>'+(claimed?'Your next gift will be ready tomorrow.':'Keep your streak alive and collect your coins.')+'</small></div><button id="claimLoginReward" class="pill hot" '+(claimed?'disabled':'')+'>'+(claimed?'✓ Collected':'Collect +'+LOGIN_REWARD_COINS[next-1]+' 🪙')+'</button></div><div class="rewards-tip">💡 '+(next===7?'Seven-day milestone: the biggest coin reward!':'Miss a day and your streak starts again. Your characters and room are always saved.')+'</div>';
 const claim=$('#claimLoginReward');if(claim)claim.onclick=()=>{const r=S.loginReward||(S.loginReward={lastClaim:'',streak:0});if(r.lastClaim===today())return;const day=loginRewardNextStreak(),coins=LOGIN_REWARD_COINS[day-1];r.lastClaim=today();r.streak=day;addCoins(coins);save();sfx.win();renderRewards();toast('Daily reward collected! +'+coins+' coins');};
}
'''
    s=s.replace("function go(name) {",block+"\nfunction go(name) {",1)
    s=s.replace("pets: renderPets, room: renderRoom }[name]","pets: renderPets, room: renderRoom, rewards: renderRewards }[name]",1)
    app.write_text(s,encoding='utf-8')
idx=game/'index.html'; h=idx.read_text(encoding='utf-8')
if 'id="rewards"' not in h:
    h=h.replace('<button class="big b7" data-go="room"><span>🏡</span>My Room</button>','<button class="big b7" data-go="room"><span>🏡</span>My Room</button>\n    <button class="big b8" data-go="rewards"><span>🎁</span>Daily Rewards</button>')
    h=h.replace('<section id="room" class="screen"><div id="roomContent"></div></section>','<section id="room" class="screen"><div id="roomContent"></div></section>\n<section id="rewards" class="screen"><div id="rewardsContent"></div></section>')
idx.write_text(h,encoding='utf-8')
css=game/'style.css'; c=css.read_text(encoding='utf-8')
if 'CHIBI_LOGIN_REWARDS_STYLE_23' not in c:
    c+=r'''
/* CHIBI_LOGIN_REWARDS_STYLE_23 */
.b8{background:linear-gradient(145deg,#ffd56e,#ff9eae)}
#rewards{display:none;overflow-y:auto;padding:2vh 2vw 4vh}#rewards.on{display:block}#rewardsContent{max-width:1000px;margin:0 auto}.rewards-hero{text-align:center;padding:2vh 2vw;border-radius:24px;background:linear-gradient(135deg,#fff0bd,#ffd5e8 55%,#e6d8ff);box-shadow:0 6px 20px #8155a522}.rewards-spark{color:#d39a34;font-size:clamp(17px,3vh,28px)}.rewards-hero-icon{font-size:clamp(42px,8vh,76px)}.rewards-hero h2{margin:.5vh 0;color:#75489e;font-size:clamp(19px,4vh,30px)}.rewards-hero p{margin:.5vh auto 1vh;color:#785c83;font-size:clamp(12px,2.1vh,17px)}.streak-count{display:inline-block;background:#fff9;padding:7px 18px;border-radius:30px;color:#a65a7c;font-weight:900}.login-calendar{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:10px;margin:2vh 0}.login-day{min-height:clamp(95px,17vh,150px);border:2px solid #e8def6;border-radius:17px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;box-shadow:0 4px 12px #7755a511}.login-day span{font-size:clamp(22px,4.4vh,38px)}.login-day b{font-size:clamp(11px,1.8vh,15px);color:#79628e}.login-day strong{font-size:clamp(16px,2.7vh,23px);color:#a76ac4}.login-day small{font-size:clamp(9px,1.5vh,12px);color:#a08da9}.login-day.done{background:#eafff3;border-color:#9cdbb8}.login-day.active{background:#fff2c9;border-color:#f1bd52;box-shadow:0 0 0 3px #f7d98a66}.rewards-claim{display:flex;align-items:center;justify-content:space-between;gap:15px;background:#fff;border:2px solid #e7d8f6;border-radius:18px;padding:1.5vh 1.5vw}.rewards-claim b,.rewards-claim small{display:block}.rewards-claim b{font-size:clamp(14px,2.5vh,20px);color:#704b9d}.rewards-claim small{font-size:clamp(11px,1.8vh,14px);color:#887b96;margin-top:4px}.rewards-claim button{white-space:nowrap;min-height:42px}.rewards-claim button:disabled{opacity:.7}.rewards-tip{text-align:center;color:#8c7899;font-size:clamp(10px,1.7vh,14px);padding:1.5vh}
@media(max-width:800px){.login-calendar{grid-template-columns:repeat(4,minmax(0,1fr))}.login-day{min-height:95px}#rewards{padding:1.5vh 3vw 3vh}.rewards-claim{flex-direction:column;align-items:stretch;text-align:center}.rewards-claim button{width:100%}}
@media(max-height:500px){.login-day{min-height:85px}.rewards-hero{padding:1vh}.rewards-hero-icon{font-size:38px}}
'''
css.write_text(c,encoding='utf-8')
i=game/'i18n.js'; t=i.read_text(encoding='utf-8')
if 'CHIBI_LOGIN_REWARDS_TRANSLATIONS_23' not in t:
    t+=r'''
/* CHIBI_LOGIN_REWARDS_TRANSLATIONS_23 */
Object.assign(WORDS,{
'Daily Rewards':['Daily Rewards','Tägliche Belohnungen','Ежедневные награды','Щоденні нагороди'],'Daily Login Rewards':['Daily Login Rewards','Tägliche Anmeldebelohnungen','Награды за ежедневный вход','Нагороди за щоденний вхід'],'Come back every day to build your streak and collect bigger gifts.':['Come back every day to build your streak and collect bigger gifts.','Komm jeden Tag zurück, baue deine Serie auf und sammle größere Geschenke.','Заходи каждый день, поддерживай серию и получай подарки побольше.','Заходь щодня, підтримуй серію та отримуй більші подарунки.'],'day streak':['day streak','Tage in Folge','дней подряд','днів поспіль'],'Today’s reward':['Today’s reward','Heutige Belohnung','Награда сегодня','Нагорода сьогодні'],'Already collected today!':['Already collected today!','Heute bereits abgeholt!','Сегодня уже получено!','Сьогодні вже отримано!'],'Your next gift will be ready tomorrow.':['Your next gift will be ready tomorrow.','Dein nächstes Geschenk ist morgen verfügbar.','Следующий подарок будет доступен завтра.','Наступний подарунок буде доступний завтра.'],'Keep your streak alive and collect your coins.':['Keep your streak alive and collect your coins.','Halte deine Serie aufrecht und sammle deine Münzen.','Не прерывай серию и забирай монеты.','Не переривай серію та забирай монети.'],'Daily reward collected!':['Daily reward collected!','Tagesbelohnung abgeholt!','Ежедневная награда получена!','Щоденну нагороду отримано!'],'Seven-day milestone: the biggest coin reward!':['Seven-day milestone: the biggest coin reward!','Sieben-Tage-Meilenstein: die größte Münzbelohnung!','Награда за семь дней: самый большой бонус монет!','Нагорода за сім днів: найбільший бонус монет!'],'Miss a day and your streak starts again. Your characters and room are always saved.':['Miss a day and your streak starts again. Your characters and room are always saved.','Wenn du einen Tag auslässt, beginnt deine Serie von vorn. Deine Figuren und dein Zimmer bleiben gespeichert.','Пропустишь день — серия начнётся заново. Персонажи и комната сохраняются.','Пропустиш день — серія почнеться знову. Персонажі та кімната зберігаються.'],'🪙 coins':['🪙 coins','🪙 Münzen','🪙 монет','🪙 монет'],'🔥 0 day streak':['🔥 0 day streak','🔥 0 Tage in Folge','🔥 0 дней подряд','🔥 0 днів поспіль'],'✓ Collected':['✓ Collected','✓ Abgeholt','✓ Получено','✓ Отримано']
});
const loginDayLabels=[['Day 1','Tag 1','День 1','День 1'],['Day 2','Tag 2','День 2','День 2'],['Day 3','Tag 3','День 3','День 3'],['Day 4','Tag 4','День 4','День 4'],['Day 5','Tag 5','День 5','День 5'],['Day 6','Tag 6','День 6','День 6'],['Day 7','Tag 7','День 7','День 7']];
const loginStreakLabels=[['🔥 1 day streak','🔥 1 Tag in Folge','🔥 1 день подряд','🔥 1 день поспіль'],['🔥 2 day streak','🔥 2 Tage in Folge','🔥 2 дня подряд','🔥 2 дні поспіль'],['🔥 3 day streak','🔥 3 Tage in Folge','🔥 3 дня подряд','🔥 3 дні поспіль'],['🔥 4 day streak','🔥 4 Tage in Folge','🔥 4 дня подряд','🔥 4 дні поспіль'],['🔥 5 day streak','🔥 5 Tage in Folge','🔥 5 дней подряд','🔥 5 днів поспіль'],['🔥 6 day streak','🔥 6 Tage in Folge','🔥 6 дней подряд','🔥 6 днів поспіль'],['🔥 7 day streak','🔥 7 Tage in Folge','🔥 7 дней подряд','🔥 7 днів поспіль']];
const loginCollectLabels=[['Collect +25 🪙','Abholen +25 🪙','Забрать +25 🪙','Забрати +25 🪙'],['Collect +35 🪙','Abholen +35 🪙','Забрать +35 🪙','Забрати +35 🪙'],['Collect +45 🪙','Abholen +45 🪙','Забрать +45 🪙','Забрати +45 🪙'],['Collect +60 🪙','Abholen +60 🪙','Забрать +60 🪙','Забрати +60 🪙'],['Collect +75 🪙','Abholen +75 🪙','Забрать +75 🪙','Забрати +75 🪙'],['Collect +90 🪙','Abholen +90 🪙','Забрать +90 🪙','Забрати +90 🪙'],['Collect +150 🪙','Abholen +150 🪙','Забрать +150 🪙','Забрати +150 🪙']];
for(let i=0;i<7;i++){WORDS[loginDayLabels[i][0]]=loginDayLabels[i];WORDS[loginStreakLabels[i][0]]=loginStreakLabels[i];WORDS[loginCollectLabels[i][0]]=loginCollectLabels[i];}
'''
i.write_text(t,encoding='utf-8')
b=root/'app/build.gradle.kts'; v=b.read_text(encoding='utf-8'); v=re.sub(r'versionCode\s*=\s*\d+','versionCode = 14',v); v=re.sub(r'versionName\s*=\s*"[^"]+"','versionName = "2.3"',v); b.write_text(v,encoding='utf-8')
print('Applied Chibi Studio 2.3 daily login rewards')
