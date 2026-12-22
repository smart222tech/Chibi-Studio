from pathlib import Path
import sys,re
root=Path(sys.argv[1]); game=root/'app/src/main/assets/game'
app=game/'app.js'; s=app.read_text()
if 'CHIBI_PET_PLAY_21' not in s:
    s += r"""
/* CHIBI_PET_PLAY_21 */
(function(){
 const accessories=[{id:'none',icon:'✨',cost:0},{id:'bow',icon:'🎀',cost:30},{id:'crown',icon:'👑',cost:60},{id:'flower',icon:'🌼',cost:45},{id:'star',icon:'⭐',cost:50}];
 function init(){
  if(!S.pets.decor) S.pets.decor={};
  if(!Array.isArray(S.pets.accessories)) S.pets.accessories=['none'];
 }
 function decorate(){
  init(); const p=activePet(), stage=document.querySelector('.pet-stage'); if(!stage)return;
  const selected=S.pets.decor[p.id]||'none';
  const a=accessories.find(x=>x.id===selected);
  const big=stage.querySelector('.pet-big');
  if(big && a && a.id!=='none'){const badge=document.createElement('span');badge.className='pet-wear';badge.textContent=a.icon;big.appendChild(badge);}
  const panel=document.createElement('div');panel.className='pet-accessories';
  panel.innerHTML='<h3>Pet accessories</h3><div class="pet-accessory-list">'+accessories.map(x=>'<button class="pill '+(selected===x.id?'hot':'')+'" data-accessory="'+x.id+'">'+x.icon+' '+(S.pets.accessories.includes(x.id)?'✓':x.cost+' 🪙')+'</button>').join('')+'</div>';
  stage.appendChild(panel);
  panel.querySelectorAll('button').forEach(b=>b.onclick=()=>{
   const x=accessories.find(a=>a.id===b.dataset.accessory);if(!x)return;
   if(!S.pets.accessories.includes(x.id)){
    if(S.coins<x.cost){toast('Not enough coins');sfx.bad();return;}
    S.coins-=x.cost;S.pets.accessories.push(x.id);$('#coinsN').textContent=S.coins;
   }
   S.pets.decor[p.id]=x.id;save();sfx.select();renderPets();
  });
 }
 const original=renderPets;
 renderPets=function(){original();decorate();};
 const care=petCare;
 petCare=function(action){
  care(action);
  const big=document.querySelector('.pet-big');if(!big)return;
  big.classList.remove('pet-eat','pet-happy');void big.offsetWidth;
  big.classList.add(action==='feed'?'pet-eat':'pet-happy');
  const spark=document.createElement('span');spark.className='pet-reaction';spark.textContent=action==='feed'?'🍓':'💗';big.appendChild(spark);
  setTimeout(()=>spark.remove(),1000);
 };
})();
"""
    app.write_text(s)
css=game/'style.css'; c=css.read_text()
if 'CHIBI_PET_PLAY_STYLE_21' not in c:
    c+=r"""
/* CHIBI_PET_PLAY_STYLE_21 */
.pet-big{position:relative;display:inline-block}
.pet-wear{position:absolute;top:-8%;right:-5%;font-size:30%;line-height:1;filter:drop-shadow(0 2px 2px #9876a5)}
.pet-accessories{margin-top:1.5vh;border-top:1px solid #d5c6eb;padding-top:1vh}
.pet-accessories h3{font-size:clamp(16px,2.7vh,22px);margin:.4em;color:#6847a8}
.pet-accessory-list{display:flex;flex-wrap:wrap;justify-content:center;gap:6px}
.pet-accessory-list button{font-size:clamp(14px,2.4vh,20px);min-height:40px;padding:4px 10px}
.pet-eat{animation:petEat .6s ease-in-out 2!important}
.pet-happy{animation:petHappy .45s ease-in-out 3!important}
.pet-reaction{position:absolute;right:-15%;top:5%;font-size:28%;animation:petFloat 1s ease-out forwards}
@keyframes petEat{50%{transform:scale(1.12) rotate(5deg)}}
@keyframes petHappy{50%{transform:translateY(-15px) rotate(-8deg) scale(1.08)}}
@keyframes petFloat{to{transform:translateY(-40px);opacity:0}}
@media(prefers-reduced-motion:reduce){.pet-big,.pet-reaction{animation:none!important}}
"""
    css.write_text(c)
i=game/'i18n.js'; t=i.read_text()
if 'CHIBI_PET_PLAY_TRANSLATIONS_21' not in t:
    t+=r"""
/* CHIBI_PET_PLAY_TRANSLATIONS_21 */
Object.assign(WORDS,{'Pet accessories':['Pet accessories','Tier-Accessoires','Аксессуары питомца','Аксесуари улюбленця']});
if(typeof setLanguage==='function')setLanguage(S.language||'en');
"""
    i.write_text(t)
b=root/'app/build.gradle.kts'; v=b.read_text()
v=re.sub(r'versionCode\s*=\s*\d+','versionCode = 12',v)
v=re.sub(r'versionName\s*=\s*"[^"]+"','versionName = "2.1"',v); b.write_text(v)
