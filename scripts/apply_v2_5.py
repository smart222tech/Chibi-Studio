from pathlib import Path
import sys,re
root=Path(sys.argv[1]); game=root/'app/src/main/assets/game'
index=game/'index.html'; html=index.read_text(encoding='utf-8')
if 'anime-atelier.js' not in html:
    html=html.replace('</head>','<link rel="stylesheet" href="anime-atelier.css"></head>')
    html=html.replace('</body>','<script src="anime-atelier.js"></script></body>')
    index.write_text(html,encoding='utf-8')
(game/'anime-atelier.css').write_text("""
/* Chibi Studio 2.5: pastel anime atelier */
:root{--ink:#463454;--muted:#776381;--pink:#ed69a5;--paper:#fffafd}
body{background:radial-gradient(ellipse at 12% 0%,#ffe1f0 0,transparent 45%),radial-gradient(ellipse at 95% 15%,#e0ddff 0,transparent 40%),#fff7fb}
.topbar,.hero-banner,.character-preview,.editor-panel,.game-tile,.quick-card,.location,.room-preview{border:2px solid #fff9;box-shadow:0 6px 20px #775a8b20}
.hero-banner,.character-preview,.room-preview{background-image:radial-gradient(circle at 20% 20%,#fff9 0 2px,transparent 3px),radial-gradient(circle at 75% 30%,#fff9 0 3px,transparent 4px),linear-gradient(145deg,#ffe4f2,#eee5ff 60%,#e0f8f2);background-size:45px 45px,73px 73px,auto}
.primary,.quick-card,.location,.option,.game-tile{transition:transform .15s,box-shadow .15s}
.primary:active,.quick-card:active,.location:active,.option:active{transform:scale(.97)}
.editor-tabs button.selected,.option.selected{border-color:#e96ba5;background:#fff0f7;color:#853d70}
.character-preview svg,.hero-stage svg,.room-character svg{filter:drop-shadow(0 5px 5px #60457433)}
button:focus-visible{outline:3px solid #824c9e;outline-offset:2px}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;transition-duration:.01ms!important}}
""",encoding='utf-8')
(game/'anime-atelier.js').write_text(r"""
/* CHIBI_ANIME_ATELIER_25: non-destructive SVG shading for character art */
(function(){
 if(typeof charSVG!=='function')return;
 const original=charSVG;let serial=0;
 charSVG=function(){
  const markup=original.apply(this,arguments);
  if(typeof markup!=='string'||!markup.includes('<svg'))return markup;
  try{
   const doc=new DOMParser().parseFromString(markup,'image/svg+xml');
   const svg=doc.documentElement;
   if(svg.localName!=='svg'||doc.querySelector('parsererror'))return markup;
   const ns='http://www.w3.org/2000/svg',defs=doc.createElementNS(ns,'defs'),prefix='atelier'+(++serial)+'_',colors=new Map();
   svg.insertBefore(defs,svg.firstChild);
   for(const el of svg.querySelectorAll('[fill]')){
    const fill=el.getAttribute('fill');
    if(!/^#[0-9a-f]{6}$/i.test(fill))continue;
    const rgb=parseInt(fill.slice(1),16),r=rgb>>16,g=(rgb>>8)&255,b=rgb&255;
    if(Math.max(r,g,b)<65||Math.min(r,g,b)>242)continue;
    let id=colors.get(fill);
    if(!id){
     id=prefix+colors.size;colors.set(fill,id);
     const grad=doc.createElementNS(ns,'linearGradient');
     grad.setAttribute('id',id);grad.setAttribute('x1','0%');grad.setAttribute('y1','0%');grad.setAttribute('x2','75%');grad.setAttribute('y2','100%');
     const shade=(n,k)=>Math.max(0,Math.min(255,Math.round(n*k)));
     const hex=(k)=>'#'+[r,g,b].map(n=>shade(n,k).toString(16).padStart(2,'0')).join('');
     for(const [offset,color] of [['0%',hex(1.12)],['48%',fill],['100%',hex(.82)]]){
      const stop=doc.createElementNS(ns,'stop');stop.setAttribute('offset',offset);stop.setAttribute('stop-color',color);grad.appendChild(stop);
     }
     defs.appendChild(grad);
    }
    el.setAttribute('fill','url(#'+id+')');
   }
   return new XMLSerializer().serializeToString(svg);
  }catch(e){return markup;}
 };
})();
""",encoding='utf-8')
b=root/'app/build.gradle.kts'; s=b.read_text(encoding='utf-8')
s=re.sub(r'versionCode\s*=\s*\d+','versionCode = 16',s)
s=re.sub(r'versionName\s*=\s*"[^"]+"','versionName = "2.5"',s)
b.write_text(s,encoding='utf-8')
print('Applied anime atelier 2.5')
