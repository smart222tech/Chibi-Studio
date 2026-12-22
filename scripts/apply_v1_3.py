from pathlib import Path
import sys
root=Path(sys.argv[1])
p=root/'app/src/main/assets/game/app.js'
s=p.read_text()
if 'const TRACKS=[' in s and 'function openSettings()' in s:
    print('Chibi Studio 1.3 already applied; keeping current source')
    sys.exit(0)
s=s.replace("  if (typeof s.sound !== 'boolean') s.sound = true;\n  return s;", "  if (typeof s.sound !== 'boolean') s.sound = true;\n  if (typeof s.music !== 'boolean') s.music = false;\n  if (!Number.isInteger(s.musicTrack) || s.musicTrack < 0 || s.musicTrack > 9) s.musicTrack = 0;\n  return s;")
start=s.index('// ---------- звук ----------')
end=s.index('// ---------- окна ----------')
audio="""// ---------- atmospheric audio engine ----------
let actx=null,musicTimer=null,musicStep=0;
const TRACKS=[
{name:'Starlight Waltz',bpm:104,wave:'sine',notes:[523,659,784,659,587,698,880,698,523,659,784,1047,880,784,659,587]},
{name:'Candy Clouds',bpm:118,wave:'triangle',notes:[392,494,587,494,440,554,659,554,392,494,587,784,659,587,494,440]},
{name:'Moonlit Garden',bpm:82,wave:'sine',notes:[330,392,494,392,294,370,440,370,330,392,494,587,494,440,392,370]},
{name:'Neon Dreams',bpm:126,wave:'sawtooth',notes:[440,554,659,554,370,440,554,440,494,622,740,622,392,494,587,494]},
{name:'Cherry Blossom',bpm:92,wave:'triangle',notes:[587,698,784,698,523,659,784,659,440,523,659,784,698,659,523,494]},
{name:'Ocean Lullaby',bpm:76,wave:'sine',notes:[262,330,392,330,220,294,349,294,262,330,392,494,392,349,330,294]},
{name:'Pixel Parade',bpm:132,wave:'square',notes:[659,784,988,784,587,698,880,698,523,659,784,988,880,784,698,659]},
{name:'Aurora',bpm:88,wave:'sine',notes:[349,440,523,440,392,494,587,494,294,370,440,587,523,494,440,392]},
{name:'Magic Atelier',bpm:110,wave:'triangle',notes:[494,587,740,587,440,523,659,523,370,440,587,740,659,587,523,494]},
{name:'Festival Lights',bpm:120,wave:'triangle',notes:[523,659,784,1047,784,659,587,698,880,1047,880,698,494,587,740,988]}];
function audioContext(){try{const A=window.AudioContext||window.webkitAudioContext;if(!A)return null;if(!actx)actx=new A();if(actx.state==='suspended')actx.resume().catch(()=>{});return actx;}catch(e){return null;}}
function tone(f,d,w='sine',v=.05,delay=0,music=false){if(!music&&!S.sound)return;const c=audioContext();if(!c)return;const o=c.createOscillator(),g=c.createGain(),t=c.currentTime+delay;o.type=w;o.frequency.setValueAtTime(f,t);g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+.012);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g);g.connect(c.destination);o.start(t);o.stop(t+d+.03);o.onended=()=>{o.disconnect();g.disconnect();};}
function stopMusic(){if(musicTimer){clearTimeout(musicTimer);musicTimer=null;}}
function musicTick(){if(!S.music)return;const tr=TRACKS[S.musicTrack],beat=60/tr.bpm/2,i=musicStep++%tr.notes.length;tone(tr.notes[i],beat*.78,tr.wave,.018,0,true);if(i%4===0)tone(tr.notes[i]/2,beat*1.7,'sine',.025,0,true);if(i%8===4)tone(tr.notes[i]*1.5,beat*.42,'triangle',.012,beat*.5,true);musicTimer=setTimeout(musicTick,beat*1000);}
function startMusic(){stopMusic();musicStep=0;if(S.music&&audioContext())musicTick();}
function unlockAudio(){document.removeEventListener('touchstart',unlockAudio,true);document.removeEventListener('click',unlockAudio,true);audioContext();if(S.music)startMusic();}
document.addEventListener('touchstart',unlockAudio,true);document.addEventListener('click',unlockAudio,true);
const sfx={
tap:()=>{tone(740,.055,'triangle',.035);tone(1110,.075,'sine',.018,.025);},
select:()=>{tone(660,.08,'sine',.04);tone(880,.12,'triangle',.035,.045);tone(1175,.16,'sine',.025,.09);},
coin:()=>{[988,1319,1568,1976].forEach((f,i)=>tone(f,.18,'sine',.05,i*.065));},
bad:()=>{tone(240,.16,'triangle',.05);tone(185,.22,'sawtooth',.035,.08);},
star:r=>[523,659,784,988,1175].slice(0,Math.min(5,r+2)).forEach((f,i)=>tone(f,.2,'sine',.045,i*.075)),
jump:()=>{tone(330,.11,'triangle',.045);tone(660,.16,'sine',.035,.045);},
win:()=>[523,659,784,1047,1319].forEach((f,i)=>tone(f,.26,'triangle',.05,i*.11)),
wardrobe:()=>{tone(880,.08,'sine',.035);tone(1175,.12,'triangle',.035,.06);}
};
function openSettings(){const opts=TRACKS.map((t,i)=>'<option value="'+i+'" '+(S.musicTrack===i?'selected':'')+'>'+(i+1)+'. '+t.name+'</option>').join('');modal('<h2>⚙️ Settings</h2><div class="settings-row"><label>Sound effects</label><button class="pill" id="setSfx">'+(S.sound?'ON 🔊':'OFF 🔇')+'</button></div><div class="settings-row"><label>Background music</label><button class="pill" id="setMusic">'+(S.music?'ON 🎵':'OFF')+'</button></div><div class="settings-row"><label>Music theme</label><select id="musicTrack">'+opts+'</select></div><div class="settings-row"><label>Original music collection</label><span>10 themes · offline</span></div><div class="row"><button class="pill hot" onclick="closeModal()">Done</button></div>');$('#setSfx').onclick=()=>{S.sound=!S.sound;$('#setSfx').textContent=S.sound?'ON 🔊':'OFF 🔇';save();if(S.sound)sfx.select();};$('#setMusic').onclick=()=>{S.music=!S.music;$('#setMusic').textContent=S.music?'ON 🎵':'OFF';save();S.music?startMusic():stopMusic();if(S.music)sfx.select();};$('#musicTrack').onchange=e=>{S.musicTrack=+e.target.value;save();if(S.music)startMusic();sfx.select();};}
"""
s=s[:start]+audio+s[end:]
s=s.replace('<button id="btnSound" class="round" aria-label="Звук">🔊</button>','<button id="btnSound" class="round" aria-label="Sound">🔊</button><button id="btnSettings" class="round" aria-label="Settings">⚙️</button>')
s=s.replace("$('#btnSound').onclick = () => { S.sound = !S.sound; save(); $('#btnSound').textContent = S.sound ? '🔊' : '🔇'; if (S.sound) sfx.tap(); };","$('#btnSound').onclick = () => { S.sound = !S.sound; save(); $('#btnSound').textContent = S.sound ? '🔊' : '🔇'; if (S.sound) sfx.select(); };\n$('#btnSettings').onclick = openSettings;")
s=s.replace("$('#btnSound').textContent = S.sound ? '🔊' : '🔇';\ngo('home');","$('#btnSound').textContent = S.sound ? '🔊' : '🔇';\ngo('home');\ndocument.addEventListener('pointerdown',e=>{const b=e.target.closest('button,[role=button],.pill,.item,.slot,.gcard,.pullbtn');if(!b||b.disabled)return;b.classList.remove('pressed');void b.offsetWidth;b.classList.add('pressed');setTimeout(()=>b.classList.remove('pressed'),190);},true);")
s=s.replace("save(); sfx.tap(); renderGrid(); drawPreview();","save(); sfx.wardrobe(); renderGrid(); drawPreview();")
p.write_text(s)
h=root/'app/src/main/assets/game/index.html'
x=h.read_text().replace('<html lang="ru">','<html lang="en">').replace('<title>Чиби Студия</title>','<title>Chibi Studio</title>').replace('<button id="btnSound" class="round" aria-label="Звук">🔊</button>','<button id="btnSound" class="round" aria-label="Sound">🔊</button><button id="btnSettings" class="round" aria-label="Settings">⚙️</button>')
h.write_text(x)
c=root/'app/src/main/assets/game/style.css'
c.write_text(c.read_text()+'\nbutton,.pill,.item,.slot,.gcard,.pullbtn{transform-origin:center;transition:transform .14s cubic-bezier(.2,.8,.2,1),filter .14s,box-shadow .14s}button.pressed,.pill.pressed,.item.pressed,.slot.pressed,.gcard.pressed,.pullbtn.pressed{transform:translateY(3px) scale(.965);filter:brightness(1.12) saturate(1.15);box-shadow:0 0 0 4px rgba(255,255,255,.55),0 0 22px rgba(122,79,216,.35)}.settings-row{display:flex;align-items:center;justify-content:space-between;gap:4vw;padding:1.2vh 1vw;margin:1vh 0;background:#f4efff;border-radius:14px;font-size:3.3vh;font-weight:800}.settings-row select{max-width:55vw;padding:1vh 2vw;border:2px solid #c8b5ff;border-radius:12px;font:inherit;color:#4a3a66;background:white}#btnSettings{font-size:3.8vh}\n')
(root/'app/src/main/res/values/strings.xml').write_text('<resources>\n<string name="app_name">Chibi Studio</string>\n</resources>\n')
g=root/'app/build.gradle.kts'
g.write_text(g.read_text().replace('versionCode = 3','versionCode = 4').replace('versionName = "1.2"','versionName = "1.3"'))
