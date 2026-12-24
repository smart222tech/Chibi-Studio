'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const projectRoot = process.argv[2] || '.';
const source = fs.readFileSync(require('node:path').join(projectRoot, 'app/src/main/assets/game/save-data.js'), 'utf8');
const sandbox = { window: {} };
vm.runInNewContext(source, sandbox, { filename: 'save-data.js' });
const api = sandbox.window.ChibiSaveData;
const makeDefault = name => ({ name: name || 'Lana', hair: 'long', skin: '#fff' });

{
  const result = api.normalize({ cur: 2, chars: [{ name: 'A', hair: 'bob' }, null, { name: '  Mia  ' }] }, makeDefault);
  assert.equal(result.chars.length, 6);
  assert.equal(result.cur, 2);
  assert.equal(result.chars[0].hair, 'bob');
  assert.equal(result.chars[0].skin, '#fff');
  assert.equal(result.chars[2].name, 'Mia');
}
{
  const result = api.normalize({ cur: 99, chars: 'broken' }, makeDefault);
  assert.equal(result.cur, 0);
  assert.equal(result.chars.length, 6);
  // Recovery creates the selected slot with the explicit localized default name.
  assert.equal(result.chars[0].name, 'Лана');
  assert.equal(result.chars.slice(1).every(x => x === null), true);
}
{
  const result = api.normalize({ cur: 4, chars: [null, 42, [], { name: '' }] }, makeDefault);
  assert.equal(result.chars[1], null);
  assert.equal(result.chars[2], null);
  assert.equal(result.chars[3].name, 'Lana');
  assert.equal(result.chars[4].name, 'Lana');
}
{
  const result = api.normalize(null, makeDefault);
  assert.equal(result.cur, 0);
  assert.equal(result.chars.length, 6);
  assert.equal(result.chars[0].name, 'Lana');
}
{
  const original = { cur: 0, coins: 73, room: { wall: 'pink' }, chars: [{ name: 'Mika' }] };
  const raw = api.createBackup(original, makeDefault, 123456);
  const backup = JSON.parse(raw);
  assert.equal(backup.format, 'chibi-studio-backup');
  assert.equal(backup.version, 1);
  assert.equal(backup.createdAt, 123456);
  const restored = api.restoreBackup(raw, makeDefault);
  assert.equal(restored.coins, 73);
  assert.equal(restored.room.wall, 'pink');
  assert.equal(restored.chars[0].name, 'Mika');
  assert.equal(restored.chars.length, 6);
}
{
  assert.throws(() => api.restoreBackup('{bad json', makeDefault), /Invalid backup JSON/);
  assert.throws(() => api.restoreBackup('{"format":"other","version":1,"save":{}}', makeDefault), /Unsupported/);
  assert.throws(() => api.restoreBackup('{"format":"chibi-studio-backup","version":99,"save":{}}', makeDefault), /Unsupported/);
}
{
  const polluted = JSON.parse('{"cur":0,"chars":[{"name":"Safe","__proto__":{"polluted":true}}]}');
  const result = api.normalize(polluted, makeDefault);
  assert.equal({}.polluted, undefined);
  assert.equal(Object.getPrototypeOf(result.chars[0]).polluted, undefined);
}
console.log('Save-data and backup tests passed (7 groups).');
