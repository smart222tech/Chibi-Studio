from pathlib import Path
import sys
game=Path(sys.argv[1])/'app/src/main/assets/game'
p=game/'app.js'
s=p.read_text()
if 'class="level-line"' not in s:
    s=s.replace("""  '<div class="mission-list">'+""","""  '<div class="level-line"><b>LV '+level+'</b><span>'+into+'/250 XP</span><div class="level-meter"><i style="width:'+Math.round(into/250*100)+'%"></i></div></div>'+
  '<div class="mission-list">'+""")
    p.write_text(s)
print('Added visible XP level progress')
