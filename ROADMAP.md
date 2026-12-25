# Roadmap

## Next build — Build 002 (proposed)

**Player-facing Save Backup Center**
- Add a clearly accessible Backup & Restore screen.
- Export a backup as a JSON file using Android/WebView-compatible file handling.
- Import a selected backup only after validating its format and showing a confirmation.
- Keep the current save untouched if import validation fails.
- Add a visible last-backup timestamp and clear success/error feedback.
- Add DE/EN/RU/UA strings for every new label and message.

## Prioritized backlog

### High
1. Backup/restore UI with safe import validation and recovery path.
2. Runtime regression checks for existing saves, character slots, room layout and currency.
3. Verify localization completeness and navigation/back-button visibility across all screens.

### Medium
1. Character editor expansion: hairstyles, facial expressions, outfits and color variants.
2. Character animation and pose presets.
3. Photo Studio with backgrounds, poses, lighting and saved scenes.

### Low / long-term
1. Pet companion progression and interaction depth.
2. Story quests, collections and reward tracks.
3. Additional room themes and seasonal content.

## Design constraints

- Preserve the existing Kotlin + WebView + HTML/JS/SVG architecture.
- Do not migrate to Compose, Godot or another engine without explicit approval.
- Preserve existing save fields and unknown extension fields when normalizing or restoring.
- Keep all player-facing strings localized in German, English, Russian and Ukrainian.
- Prefer small, testable feature slices over broad rewrites.
