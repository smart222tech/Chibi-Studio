from pathlib import Path
import re, sys

root = Path(sys.argv[1])
game = root / "app/src/main/assets/game"
index = game / "index.html"
html = index.read_text(encoding="utf-8")
if "save-data.js" not in html:
    marker = '<script src="app.js"></script>'
    if marker not in html:
        raise SystemExit("Cannot find app.js script tag")
    html = html.replace(marker, '<script src="save-data.js"></script>' + marker, 1)
    index.write_text(html, encoding="utf-8")

helper = r"""/* CHIBI_SAVE_DATA_RECOVERY_28 */
(function (root) {
  'use strict';
  function normalize(save, makeDefault) {
    const data = save && typeof save === 'object' && !Array.isArray(save) ? save : {};
    const source = Array.isArray(data.chars) ? data.chars : [];
    const chars = Array.from({ length: 6 }, (_, index) => {
      const item = source[index];
      if (!item || typeof item !== 'object' || Array.isArray(item)) return null;
      const base = makeDefault();
      const fallbackName = base.name;
      const merged = Object.assign({}, base, item);
      merged.name = typeof item.name === 'string' && item.name.trim()
        ? item.name.trim().slice(0, 14)
        : fallbackName;
      return merged;
    });
    const current = Number.isInteger(data.cur) && data.cur >= 0 && data.cur < 6 ? data.cur : 0;
    if (!chars[current]) chars[current] = makeDefault('Лана');
    data.chars = chars;
    data.cur = current;
    return data;
  }
  root.ChibiSaveData = Object.freeze({ normalize });
})(window);
"""
(game / "save-data.js").write_text(helper, encoding="utf-8")

app = game / "app.js"
source = app.read_text(encoding="utf-8")
marker = "  if(!Number.isInteger(s.room.selected)||s.room.selected<0||s.room.selected>=s.room.items.length)s.room.selected=-1;\n  return s;"
replacement = "  if(!Number.isInteger(s.room.selected)||s.room.selected<0||s.room.selected>=s.room.items.length)s.room.selected=-1;\n  if (window.ChibiSaveData) s = window.ChibiSaveData.normalize(s, defaultChar);\n  return s;"
if "window.ChibiSaveData.normalize(s, defaultChar)" not in source:
    if marker not in source:
        raise SystemExit("Could not locate save normalization insertion point")
    source = source.replace(marker, replacement, 1)
    app.write_text(source, encoding="utf-8")

build = root / "app/build.gradle.kts"
gradle = build.read_text(encoding="utf-8")
gradle = re.sub(r"versionCode\s*=\s*\d+", "versionCode = 19", gradle)
gradle = re.sub(r'versionName\s*=\s*"[^"]+"', 'versionName = "2.8"', gradle)
build.write_text(gradle, encoding="utf-8")

changelog = root / "CHANGELOG.md"
if changelog.exists():
    old = changelog.read_text(encoding="utf-8")
    if "## 2.8" not in old:
        changelog.write_text(
            "## 2.8\n- Hardened local character-save recovery: six slots are normalized, invalid entries are safely replaced, and the selected slot is range-checked.\n- Existing save keys and valid character data remain compatible.\n\n" + old,
            encoding="utf-8"
        )
print("Applied Chibi Studio 2.8 save-data recovery")
