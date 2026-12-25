# Build Report

# BUILD REPORT — Build 001

Date: 2026-12-25  
App version: 2.9  
Workflow: [GitHub Actions run #98](https://github.com/smart222tech/Chibi-Studio/actions/runs/51815944402)  
Commit: `b8694caf68a1b0d9504f2d233997b6e34db40ef2`

## 1. Completed changes

- Added save-data recovery/normalization helper.
- Added a versioned JSON backup and restore API.
- Fixed CI step ordering so the complete backup tests run only after the backup API is installed.
- Persisted the updated Android project archive and exported a source snapshot.

## 2. New features

- Internal backup creation and restore functions are available through `window.ChibiSaveData`.
- Backup data includes a format marker, version and timestamp.
- This build does not yet include a player-facing backup screen or file picker.

## 3. Bug fixes

- Fixed the workflow failure caused by running backup API tests during the earlier 2.8 recovery step, before `createBackup` and `restoreBackup` existed.

## 4. Visual and gameplay improvements

- No verified visual or gameplay changes in this cycle. The work focused on save reliability and backup infrastructure.

## 5. Technical improvements

- Save normalization covers six character slots in the regression suite.
- Backup restore validates input and rejects unsupported payloads.
- Regression tests cover malformed data and unsafe prototype keys.

## 6. Build status

- Build number: 001
- App version: 2.9
- GitHub Actions: success
- JavaScript syntax checks: passed
- Save-data tests: seven groups passed
- Android debug APK: generated and uploaded as `Chibi-Studio-APK`
- Device/manual QA: not yet verified
- Release signing: not performed; this is a debug APK

## 7. What to improve next

1. **Backup & Restore screen** — let players export/import their saves; Priority: High.
2. **Real-save migration tests** — verify older player data and room state remain intact; Priority: High.
3. **Localization and navigation audit** — ensure every new screen is translated and back navigation is obvious; Priority: High.
4. **Character editor content** — expand hairstyles, expressions and outfits; Priority: Medium.
5. **Photo Studio** — save characters in scenes with poses and backgrounds; Priority: Medium.

## 8. Long-term roadmap

- Character animation and pose library.
- Deeper pet interactions.
- Story quests, collections and rewards.
- More room themes and seasonal content.

## 9. Recommended next build

**Build 002 — Player-facing Save Backup Center**

Implement localized export/import UI, safe file selection, format validation, confirmation before overwriting current progress, and explicit success/error states. Add regression tests ensuring failed imports never modify the active save.
