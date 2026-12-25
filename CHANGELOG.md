# Changelog

## Build 001 — Chibi Studio 2.9 (2026-12-25)

- Added save-data normalization and recovery for up to six character slots.
- Added a versioned JSON backup/restore engine in `save-data.js`.
- Backup payloads include a format identifier, schema version, timestamp and normalized save data.
- Added validation for malformed JSON, unsupported formats/versions and unsafe prototype keys.
- Corrected GitHub Actions validation order: backup API tests now run after the 2.9 backup engine is installed.
- Verified the complete Android debug build and uploaded the APK artifact.

### Validation scope

The workflow passed JavaScript syntax checks, seven save-data regression test groups and Android `assembleDebug`. Manual testing on physical Android devices has not yet been recorded. The backup engine is currently an internal API; a player-facing backup/restore screen is not included in 2.9.
