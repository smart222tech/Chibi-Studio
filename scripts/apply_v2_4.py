from pathlib import Path
import re,sys
root=Path(sys.argv[1]); game=root/'app/src/main/assets/game'
app=game/'app.js'; s=app.read_text(encoding='utf-8')
if 'CHIBI_ROOM_DRAG_ROTATE_24' not in s:
    migration="  s.room.items=s.room.items.filter(x=>x&&typeof x.id==='string'&&Number.isFinite(x.x)&&Number.isFinite(x.y)).slice(0,12);"
    if migration not in s: raise SystemExit('room item migration anchor missing')
    s=s.replace(migration,"  s.room.items=s.room.items.filter(x=>x&&typeof x.id==='string'&&Number.isFinite(x.x)&&Number.isFinite(x.y)).slice(0,12);\n  s.room.items.forEach(x=>{if(!Number.isFinite(x.rot))x.rot=0;});",1)
    old="'<button class=\"room-object '+(i===r.selected?'selected':'')+'\" data-room-item=\"'+i+'\" style=\"left:'+it.x+'%;top:'+it.y+'%;z-index:'+(10+i)+'\" aria-label=\"'+it.name+'\">'"
    new="'<button class=\"room-object '+(i===r.selected?'selected':'')+'\" data-room-item=\"'+i+'\" style=\"left:'+it.x+'%;top:'+it.y+'%;transform:translate(-50%,-50%) rotate('+(it.rot||0)+'deg);z-index:'+(10+i)+'\" aria-label=\"'+it.name+'\">'"
    if old not in s: raise SystemExit('room object render anchor missing')
    s=s.replace(old,new,1)
    oldtools='<button class="pill" data-move="left">←</button><button class="pill" data-move="up">↑</button><button class="pill" data-move="down">↓</button><button class="pill" data-move="right">→</button><button class="pill" data-move="delete">🗑</button>'
    newtools='<button class="pill" data-move="left">←</button><button class="pill" data-move="up">↑</button><button class="pill" data-move="down">↓</button><button class="pill" data-move="right">→</button><button class="pill" data-move="rotateL">↶</button><button class="pill" data-move="rotateR">↷</button><button class="pill" data-move="delete">🗑</button>'
    if oldtools not in s: raise SystemExit('room controls anchor missing')
    s=s.replace(oldtools,newtools,1)
    oldhint='<small class="room-hint">Select a furniture item, then use arrows to move it. Up to 12 items.</small>'
    newhint='<small class="room-hint">Drag furniture with your finger or use arrows. Rotate with ↶ ↷. Up to 12 items.</small>'
    if oldhint not in s: raise SystemExit('room hint anchor missing')
    s=s.replace(oldhint,newhint,1)
    oldhandler=" $$('#roomContent [data-room-item]').forEach(b=>b.onclick=()=>{r.selected=+b.dataset.roomItem;save();renderRoom();});"
    newhandler=r''' $$('#roomContent [data-room-item]').forEach(b=>{
  b.addEventListener('pointerdown',e=>{
   const idx=+b.dataset.roomItem,it=r.items[idx],wall=b.closest('.room-wall');if(!it||!wall)return;
   r.selected=idx;b.classList.add('selected');b.setPointerCapture(e.pointerId);
   const rect=wall.getBoundingClientRect();let moved=false;
   const move=ev=>{if(ev.pointerId!==e.pointerId)return;const dx=ev.clientX-e.clientX,dy=ev.clientY-e.clientY;if(Math.abs(dx)+Math.abs(dy)>4)moved=true;if(!moved)return;it.x=Math.max(3,Math.min(97,(ev.clientX-rect.left)/rect.width*100));it.y=Math.max(5,Math.min(95,(ev.clientY-rect.top)/rect.height*100));b.style.left=it.x+'%';b.style.top=it.y+'%';};
   const end=ev=>{if(ev.pointerId!==e.pointerId)return;b.removeEventListener('pointermove',move);b.removeEventListener('pointerup',end);b.removeEventListener('pointercancel',end);if(moved){save();renderRoom();}else{r.selected=idx;save();}};
   b.addEventListener('pointermove',move);b.addEventListener('pointerup',end);b.addEventListener('pointercancel',end);
  });
  b.onclick=e=>{if(r.selected!==+b.dataset.roomItem){r.selected=+b.dataset.roomItem;save();renderRoom();}};
 });'''
    if oldhandler not in s: raise SystemExit('room item click handler missing')
    s=s.replace(oldhandler,newhandler,1)
    oldmove="else{const delta={left:[-5,0],right:[5,0],up:[0,-5],down:[0,5]}[d];it.x=Math.max(3,Math.min(92,it.x+delta[0]));it.y=Math.max(5,Math.min(85,it.y+delta[1]));}"
    newmove="else if(d==='rotateL'||d==='rotateR'){it.rot=((it.rot||0)+(d==='rotateL'?-15:15)+360)%360;}else{const delta={left:[-5,0],right:[5,0],up:[0,-5],down:[0,5]}[d];it.x=Math.max(3,Math.min(97,it.x+delta[0]));it.y=Math.max(5,Math.min(95,it.y+delta[1]));}"
    if oldmove not in s: raise SystemExit('room move handler missing')
    s=s.replace(oldmove,newmove,1)
    s=s.replace("r.items.push({id:item.id,x:15+(r.items.length%4)*22,y:22+Math.floor(r.items.length/4)*24});","r.items.push({id:item.id,x:15+(r.items.length%4)*22,y:22+Math.floor(r.items.length/4)*24,rot:0});",1)
    s+='\n/* CHIBI_ROOM_DRAG_ROTATE_24 */\n'
    app.write_text(s,encoding='utf-8')
css=game/'style.css'; c=css.read_text(encoding='utf-8')
if 'CHIBI_ROOM_DRAG_ROTATE_STYLE_24' not in c:
    c+=r'''
/* CHIBI_ROOM_DRAG_ROTATE_STYLE_24 */
.room-object{touch-action:none;cursor:grab;user-select:none;-webkit-user-select:none}.room-object:active{cursor:grabbing}.room-object.selected{box-shadow:0 0 0 2px #ff5eae}
'''
    css.write_text(c,encoding='utf-8')
i=game/'i18n.js'; t=i.read_text(encoding='utf-8')
if 'CHIBI_ROOM_DRAG_ROTATE_TRANSLATIONS_24' not in t:
    t+=r'''
/* CHIBI_ROOM_DRAG_ROTATE_TRANSLATIONS_24 */
Object.assign(WORDS,{
'Drag furniture with your finger or use arrows. Rotate with ↶ ↷. Up to 12 items.':['Drag furniture with your finger or use arrows. Rotate with ↶ ↷. Up to 12 items.','Ziehe Möbel mit dem Finger oder nutze die Pfeile. Drehe mit ↶ ↷. Bis zu 12 Gegenstände.','Перетаскивай мебель пальцем или используй стрелки. Поворачивай кнопками ↶ ↷. До 12 предметов.','Перетягуй меблі пальцем або використовуй стрілки. Обертай кнопками ↶ ↷. До 12 предметів.']
});
'''
    i.write_text(t,encoding='utf-8')
b=root/'app/build.gradle.kts'; v=b.read_text(encoding='utf-8')
v=re.sub(r'versionCode\s*=\s*\d+','versionCode = 15',v)
v=re.sub(r'versionName\s*=\s*"[^"]+"','versionName = "2.4"',v)
b.write_text(v,encoding='utf-8')
print('Applied Chibi Studio 2.4 touch furniture and rotation')
