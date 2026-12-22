from pathlib import Path
import sys
game=Path(sys.argv[1])/'app/src/main/assets/game'
p=game/'i18n.js'
s=p.read_text()
if 'CHIBI_ARCADE_TRANSLATIONS_15' in s:
    print('Arcade translations already applied')
    raise SystemExit(0)
translations = """/* CHIBI_ARCADE_TRANSLATIONS_15 */
Object.assign(WORDS,{
'Bubble Pop':['Bubble Pop','Blasen-Pop','Bubble Pop','Бульбашки'],
'Лопай магические пузыри, избегай бомб':['Pop magic bubbles, avoid bombs','Lass magische Blasen platzen und weiche Bomben aus','Лопай магические пузыри, избегай бомб','Лускай магічні бульбашки й оминай бомби'],
'Милые друзья':['Cute Friends','Niedliche Freunde','Милые друзья','Милі друзі'],
'Поймай зверят, пока они не спрятались':['Catch the little friends before they hide','Fange die kleinen Freunde, bevor sie sich verstecken','Поймай зверят, пока они не спрятались','Лови звірят, поки вони не сховалися'],
'Color Quest':['Color Quest','Farben-Quest','Цветовой квест','Кольоровий квест'],
'Найди цвет по образцу на скорость':['Find the sample color quickly','Finde schnell die passende Farbe','Найди цвет по образцу на скорость','Швидко знайди колір за зразком'],
'Космический бег':['Space Dash','Weltraum-Ausweichlauf','Космический бег','Космічний забіг'],
'Уклоняйся от метеоров и собирай звёзды':['Dodge meteors and collect stars','Weiche Meteoriten aus und sammle Sterne','Уклоняйся от метеоров и собирай звёзды','Оминай метеори й збирай зорі'],
'Beat Star':['Beat Star','Beat Star','Бит-звезда','Біт-зірка'],
'Попадай в ритм и зарабатывай комбо':['Hit the rhythm and build combos','Triff den Rhythmus und baue Combos auf','Попадай в ритм и зарабатывай комбо','Влучай у ритм і збирай комбо'],
'Повтори магию':['Magic Memory','Magisches Gedächtnis','Повтори магию','Повтори магію'],
'Запоминай последовательность огней':['Remember the sequence of lights','Merke dir die Lichtsequenz','Запоминай последовательность огней','Запам’ятовуй послідовність вогнів'],
'Фруктовый дождь':['Fruit Rain','Früchteregen','Фруктовый дождь','Фруктовий дощ'],
'Лови фрукты, не хватай бомбы':['Catch fruit and avoid bombs','Fange Früchte und meide Bomben','Лови фрукты, не хватай бомбы','Лови фрукти й уникай бомб'],
'Рекорда пока нет':['No record yet','Noch kein Rekord','Рекорда пока нет','Рекорду ще немає'],
'Рекорд:':['Best:','Rekord:','Рекорд:','Рекорд:']
});
"""
s=s.replace('function loc(s){',translations+'function loc(s){')
p.write_text(s)
print('Added EN/DE/RU/UA translations for the new arcade cards')
