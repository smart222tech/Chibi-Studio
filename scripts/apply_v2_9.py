from pathlib import Path
import sys

root = Path(sys.argv[1])
game = root / "app/src/main/assets/game"
index = game / "index.html"
if 'save-data.js' not in index.read_text(encoding="utf-8"):
    raise SystemExit("save-data.js must be loaded before app.js")
helper = "/* CHIBI_SAVE_DATA_RECOVERY_29 */\n(function (root) {\n  'use strict';\n  const FORMAT = 'chibi-studio-backup';\n  const VERSION = 1;\n  function normalize(save, makeDefault) {\n    const data = save && typeof save === 'object' && !Array.isArray(save) ? save : {};\n    const source = Array.isArray(data.chars) ? data.chars : [];\n    const chars = Array.from({ length: 6 }, (_, index) => {\n      const item = source[index];\n      if (!item || typeof item !== 'object' || Array.isArray(item)) return null;\n      const base = makeDefault();\n      const fallbackName = base.name;\n      const merged = { ...base };\n      for (const key of Object.keys(item)) {\n        if (key !== '__proto__' && key !== 'prototype' && key !== 'constructor') merged[key] = item[key];\n      }\n      merged.name = typeof item.name === 'string' && item.name.trim() ? item.name.trim().slice(0, 14) : fallbackName;\n      return merged;\n    });\n    const current = Number.isInteger(data.cur) && data.cur >= 0 && data.cur < 6 ? data.cur : 0;\n    if (!chars[current]) chars[current] = makeDefault();\n    return { ...data, chars, cur: current };\n  }\n  function createBackup(save, makeDefault, now) {\n    return JSON.stringify({\n      format: FORMAT, version: VERSION,\n      createdAt: Number.isFinite(now) ? now : Date.now(),\n      save: normalize(save, makeDefault)\n    });\n  }\n  function restoreBackup(raw, makeDefault) {\n    let backup;\n    try { backup = typeof raw === 'string' ? JSON.parse(raw) : raw; }\n    catch (_) { throw new Error('Invalid backup JSON'); }\n    if (!backup || backup.format !== FORMAT || backup.version !== VERSION ||\n        !backup.save || typeof backup.save !== 'object' || Array.isArray(backup.save)) {\n      throw new Error('Unsupported Chibi Studio backup');\n    }\n    return normalize(backup.save, makeDefault);\n  }\n  root.ChibiSaveData = Object.freeze({ normalize, createBackup, restoreBackup });\n})(window);\n"
(game / "save-data.js").write_text(helper, encoding="utf-8")

build = root / "app/build.gradle.kts"
gradle = build.read_text(encoding="utf-8")
if "versionCode = 19" not in gradle or 'versionName = "2.8"' not in gradle:
    raise SystemExit("Unexpected Android version before 2.9 patch")
gradle = gradle.replace("versionCode = 19", "versionCode = 20")
gradle = gradle.replace('versionName = "2.8"', 'versionName = "2.9"')
build.write_text(gradle, encoding="utf-8")

changelog = root / "CHANGELOG.md"
if changelog.exists():
    old = changelog.read_text(encoding="utf-8")
    if "## 2.9" not in old:
        changelog.write_text("""## 2.9
- Added a versioned JSON backup/restore engine for all game-save fields, including characters and room state.
- Backup restore validates format/version and reuses the same six-slot recovery rules; no legacy save key is changed.

""" + old, encoding="utf-8")
print("Applied Chibi Studio 2.9 backup engine")
