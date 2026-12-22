from pathlib import Path
import sys
root=Path(sys.argv[1])
game=root/'app/src/main/assets/game'
p=game/'i18n.js'
js=r"""/* CHIBI_I18N_14 — offline EN/DE/RU/UA localization */
'use strict';
if(!S.language) S.language='en';
const LANGS={en:'English',de:'Deutsch',ru:'Русский',uk:'Українська'};
const WORDS={
'Назад':['Back','Zurück','Назад','Назад'],'Чиби Студия':['Chibi Studio','Chibi Studio','Чиби Студия','Chibi Studio'],
'Персонаж':['Character','Charakter','Персонаж','Персонаж'],'Студия':['Studio','Studio','Студия','Студія'],'Мини-игры':['Mini-games','Minispiele','Мини-игры','Мініігри'],'Гача':['Gacha','Gacha','Гача','Гача'],
'Подарок дня':['Daily gift','Tagesgeschenk','Подарок дня','Подарунок дня'],'Имя':['Name','Name','Имя','Ім’я'],'Румянец':['Blush','Rouge','Румянец','Рум’янець'],
'Звездопад':['Starfall','Sternenregen','Звездопад','Зорепад'],'Прыг-скок':['Hop & Run','Hüpf & Lauf','Прыг-скок','Стрибки'],'Пары':['Matching Pairs','Paare finden','Пары','Пари'],
'Звёздный баннер':['Star Banner','Sternenbanner','Звёздный баннер','Зоряний банер'],'Крутить ×1':['Pull ×1','Ziehen ×1','Крутить ×1','Крутити ×1'],'Крутить ×10':['Pull ×10','Ziehen ×10','Крутить ×10','Крутити ×10'],
'Волосы':['Hair','Haare','Волосы','Волосся'],'Глаза':['Eyes','Augen','Глаза','Очі'],'Брови':['Eyebrows','Augenbrauen','Брови','Брови'],'Рот':['Mouth','Mund','Рот','Рот'],'Верх':['Top','Oberteil','Верх','Верх'],'Низ':['Bottom','Unterteil','Низ','Низ'],'Обувь':['Shoes','Schuhe','Обувь','Взуття'],'Аксессуары':['Accessories','Accessoires','Аксессуары','Аксесуари'],'Кожа':['Skin','Haut','Кожа','Шкіра'],
'Комната':['Room','Zimmer','Комната','Кімната'],'Класс':['Classroom','Klassenzimmer','Класс','Клас'],'Парк':['Park','Park','Парк','Парк'],'Пляж':['Beach','Strand','Пляж','Пляж'],'Ночь':['Night','Nacht','Ночь','Ніч'],'Сцена':['Stage','Bühne','Сцена','Сцена'],
'Обычный':['Common','Gewöhnlich','Обычный','Звичайний'],'Редкий':['Rare','Selten','Редкий','Рідкісний'],'Супер-редкий':['Super Rare','Sehr selten','Супер-редкий','Дуже рідкісний'],'Легенда':['Legendary','Legendär','Легенда','Легенда'],
'Короткая':['Short','Kurz','Короткая','Коротке'],'Длинная':['Long','Lang','Длинная','Довге'],'Каре':['Bob','Bob','Каре','Каре'],'Хвостики':['Twin Tails','Zöpfe','Хвостики','Хвостики'],'Хвост':['Ponytail','Pferdeschwanz','Хвост','Хвіст'],'Пучки':['Buns','Dutt','Пучки','Пучки'],'Ёжик':['Spiky','Stachelig','Ёжик','Їжачок'],'Волны':['Waves','Wellen','Волны','Хвилі'],'Принцесса':['Princess','Prinzessin','Принцесса','Принцеса'],
'Круглые':['Round','Rund','Круглые','Круглі'],'Острые':['Sharp','Scharf','Острые','Гострі'],'Сонные':['Sleepy','Müde','Сонные','Сонні'],'Улыбка':['Smile','Lächeln','Улыбка','Посмішка'],'Смех':['Laugh','Lachen','Смех','Сміх'],'Футболка':['T-shirt','T-Shirt','Футболка','Футболка'],'Худи':['Hoodie','Hoodie','Худи','Худі'],'Платье':['Dress','Kleid','Платье','Сукня'],'Брюки':['Trousers','Hose','Брюки','Штани'],'Шорты':['Shorts','Shorts','Шорты','Шорти'],'Юбка':['Skirt','Rock','Юбка','Спідниця'],'Кеды':['Sneakers','Sneaker','Кеды','Кеди'],'Сапоги':['Boots','Stiefel','Сапоги','Чоботи'],'Очки':['Glasses','Brille','Очки','Окуляри'],'Корона':['Crown','Krone','Корона','Корона'],'Крылья':['Wings','Flügel','Крылья','Крила'],
'Игра окончена':['Game over','Spiel vorbei','Игра окончена','Гру завершено'],'Очки:':['Score:','Punkte:','Очки:','Бали:'],'Рекорд:':['Best:','Rekord:','Рекорд:','Рекорд:'],'Монеты:':['Coins:','Münzen:','Монеты:','Монети:'],
'Подарок уже получен. Приходи завтра!':['You already collected today’s gift. Come back tomorrow!','Du hast dein Tagesgeschenk bereits abgeholt. Komm morgen wieder!','Подарок уже получен. Приходи завтра!','Ти вже отримав сьогоднішній подарунок. Повертайся завтра!'],
'Открывается в Гаче ✨':['Unlock it in Gacha ✨','Schalte es in Gacha frei ✨','Открывается в Гаче ✨','Відкрий у Ґачі ✨'],'Без имени':['Unnamed','Ohne Namen','Без имени','Без імені'],'На сцене максимум 6 героев':['The stage can hold up to 6 characters','Auf die Bühne passen maximal 6 Figuren','На сцене максимум 6 героев','На сцені може бути до 6 персонажів'],
'Сначала нажми на героя на сцене':['Select a character on the stage first','Wähle zuerst eine Figur auf der Bühne','Сначала нажми на героя на сцене','Спочатку вибери персонажа на сцені'],'Убрать':['Remove','Entfernen','Убрать','Прибрати'],'Готово':['Done','Fertig','Готово','Готово'],'Выбери фон':['Choose a background','Hintergrund auswählen','Выбери фон','Обери тло'],'Картинка сохранена':['Image saved','Bild gespeichert','Картинка сохранена','Зображення збережено'],'Не получилось сохранить':['Could not save','Speichern fehlgeschlagen','Не получилось сохранить','Не вдалося зберегти']
};
function loc(s){const i=({en:0,de:1,ru:2,uk:3})[S.language]??0;const t=s.trim();let key=WORDS[t]?t:Object.keys(WORDS).find(k=>t.startsWith(WORDS[k][0])||t.startsWith(WORDS[k][1])||t.startsWith(WORDS[k][2])||t.startsWith(WORDS[k][3]));if(!key)key=Object.keys(WORDS).find(k=>t.startsWith(k));if(!key)return s;const variants=WORDS[key],from=variants.find(v=>t.startsWith(v));if(!from)return s;return s.replace(from,variants[i]);}
function translate(root){const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const v=loc(n.nodeValue);if(v!==n.nodeValue)n.nodeValue=v;}if(root.querySelectorAll)root.querySelectorAll('[placeholder],[aria-label]').forEach(e=>['placeholder','aria-label'].forEach(a=>{let v=e.getAttribute(a);if(v)e.setAttribute(a,loc(v));}));}
function setLanguage(v){if(!LANGS[v])return;S.language=v;save();document.documentElement.lang=v==='uk'?'uk':v;translate(document.body);if(typeof go==='function')go(screen);}
const observer=new MutationObserver(rs=>rs.forEach(r=>r.addedNodes.forEach(n=>{if(n.nodeType===3){let v=loc(n.nodeValue);if(v!==n.nodeValue)n.nodeValue=v;}else if(n.nodeType===1)translate(n);})));
observer.observe(document.body,{childList:true,subtree:true});
function openSettings(){const themes=TRACKS.map((t,i)=>'<option value="'+i+'" '+(S.musicTrack===i?'selected':'')+'>'+(i+1)+'. '+t.name+'</option>').join('');const langs=Object.entries(LANGS).map(([k,v])=>'<option value="'+k+'" '+(S.language===k?'selected':'')+'>'+v+'</option>').join('');modal('<h2>⚙️ Settings</h2><div class="settings-row"><label>Language / Sprache / Язык / Мова</label><select id="setLanguage">'+langs+'</select></div><div class="settings-row"><label>Sound effects</label><button class="pill" id="setSfx">'+(S.sound?'ON 🔊':'OFF 🔇')+'</button></div><div class="settings-row"><label>Background music</label><button class="pill" id="setMusic">'+(S.music?'ON 🎵':'OFF')+'</button></div><div class="settings-row"><label>Music theme</label><select id="musicTrack">'+themes+'</select></div><div class="settings-row"><label>Original music collection</label><span>10 themes · offline</span></div><div class="row"><button class="pill hot" onclick="closeModal()">Done</button></div>');$('#setLanguage').onchange=e=>{setLanguage(e.target.value);openSettings();};$('#setSfx').onclick=()=>{S.sound=!S.sound;$('#setSfx').textContent=S.sound?'ON 🔊':'OFF 🔇';save();if(S.sound)sfx.select();};$('#setMusic').onclick=()=>{S.music=!S.music;$('#setMusic').textContent=S.music?'ON 🎵':'OFF';save();S.music?startMusic():stopMusic();if(S.music)sfx.select();};$('#musicTrack').onchange=e=>{S.musicTrack=+e.target.value;save();if(S.music)startMusic();sfx.select();};}
$('#btnSettings').onclick=openSettings;translate(document.body);
"""
p.write_text(js)
idx=game/'index.html'
s=idx.read_text().replace('<script src="app.js"></script>','<script src="app.js"></script>\n<script src="i18n.js"></script>')
idx.write_text(s)
b=root/'app/build.gradle.kts'
s=b.read_text().replace('versionCode = 4','versionCode = 5').replace('versionName = "1.3"','versionName = "1.4"')
b.write_text(s)
print('Applied Chibi Studio 1.4 localization')
