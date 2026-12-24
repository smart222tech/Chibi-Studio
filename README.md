# Chibi Studio

Chibi Studio is a character-creation project by PVUL. The repository includes JavaScript save-data logic and a Node.js regression test for character-save normalization and backup/restore.

## Confirmed save-data behavior

The checked-in test `scripts/test_save_data.js` verifies that the save-data module:

- Normalizes character-save data and repairs malformed or incomplete slots.
- Maintains six character slots in the tested save format.
- Supplies default character values when fields are missing.
- Creates and restores versioned JSON backups.
- Rejects invalid JSON and unsupported backup formats.

The test reads `app/src/main/assets/game/save-data.js` from the project root. Other gameplay/editor features must be verified against the current application source before being described as released functionality.

## Development and tests

The repository includes a Node.js test script:

```bash
node scripts/test_save_data.js
```

The test expects the application asset at `app/src/main/assets/game/save-data.js`.

## Release readiness

This README update does not establish that the Android application builds or is ready for Google Play. Before release, verify the actual Android project configuration, application ID, SDK levels, permissions, release signing, runtime behavior, store assets, privacy disclosures and a final public privacy policy.

No Google Play release is performed by this repository.
