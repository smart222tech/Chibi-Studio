from pathlib import Path
import sys
p=Path(sys.argv[1])/'app/src/main/assets/game/i18n.js'
s=p.read_text()
if 'CHIBI_LEVEL_TRANSLATIONS_17' not in s:
    block="""/* CHIBI_LEVEL_TRANSLATIONS_17 */
Object.assign(WORDS,{
'Level':['Level','Level','Уровень','Рівень'],
'Level up!':['Level up!','Levelaufstieg!','Новый уровень!','Новий рівень!'],
'Daily challenge complete!':['Daily challenge complete!','Tagesherausforderung abgeschlossen!','Ежедневное задание выполнено!','Щоденне завдання виконано!']
});
"""
    s=s.replace('function loc(s){',block+'function loc(s){')
    p.write_text(s)
print('Level translations refreshed')
