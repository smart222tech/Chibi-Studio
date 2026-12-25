# Chibi Studio

**Developer / Publisher:** PVUL  
**Current version:** 2.9  
**Latest completed cycle:** Build 001

Chibi Studio is an Android character-creation game built on the existing Kotlin + WebView architecture, with HTML, JavaScript and SVG game assets. Development is incremental: preserve working behavior, protect player data and verify each build before calling it complete.

## Build 001 — Save recovery and backup foundation

- Save-data normalization and recovery for six character slots.
- Versioned JSON backup creation and restore API.
- Validation for malformed backup data and unsupported formats/versions.
- Regression tests for backup/restore and unsafe prototype keys.

**Important:** Build 2.9 includes the backup engine as an internal JavaScript API. A player-facing Backup & Restore screen is planned for Build 002 and is not yet available in the game UI.

## Development and tests

The save-data regression suite is:

```bash
node scripts/test_save_data.js
```

The GitHub Actions workflow applies the project patches, checks JavaScript syntax, runs save-data tests and builds the Android debug APK.

Latest verified workflow: [Build 001 — GitHub Actions #98](https://github.com/smart222tech/Chibi-Studio/actions/runs/51815944402).

## Project documentation

- [CHANGELOG.md](CHANGELOG.md) — implemented changes by build.
- [ROADMAP.md](ROADMAP.md) — prioritized future work.
- [DEVELOPMENT_STATUS.md](DEVELOPMENT_STATUS.md) — current technical state and known limitations.
- [BUILD_REPORT.md](BUILD_REPORT.md) — latest detailed build report.

## Development rules

- Preserve the current Kotlin + WebView + HTML/JS/SVG architecture.
- Avoid unnecessary rewrites.
- Keep existing saves and extension fields intact.
- Localize all player-facing strings in German, English, Russian and Ukrainian.
- Clearly separate CI-verified behavior from manual device testing.
- Treat the debug APK as a test build, not a production-signed release.

## Release readiness

A successful debug build does not establish Google Play release readiness. Production release still requires release signing, runtime/device QA, app metadata, privacy disclosures and store assets.
