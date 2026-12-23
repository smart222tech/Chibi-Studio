'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const projectRoot = process.argv[2] || '.';
const source = fs.readFileSync(require('node:path').join(projectRoot, 'app/src/main/assets/game/save-data.js'), 'utf8');
const sandbox = { window: {} };
vm.runInNewContext(source, sandbox, { filename: 'save-data.js' });
const normalize = sandbox.window.ChibiSaveData.normalize;
const makeDefault = name => ({ name: name || 'Лана', hair: 'long', skin: '#fff' });

{
  const result = normalize({ cur: 2, chars: [{ name: 'A', hair: 'bob' }, null, { name: '  Mia  ' }] }, makeDefault);
  assert.equal(result.chars.length, 6);
  assert.equal(result.cur, 2);
  assert.equal(result.chars[0].hair, 'bob');
  assert.equal(result.chars[0].skin, '#fff');
  assert.equal(result.chars[2].name, 'Mia');
  assert.equal(result.chars[2].hair, 'long');
}
{
  const result = normalize({ cur: 99, chars: 'broken' }, makeDefault);
  assert.equal(result.cur, 0);
  assert.equal(result.chars.length, 6);
  assert.equal(result.chars[0].name, 'Лана');
  assert.equal(result.chars.slice(1).every(x => x === null), true);
}
{
  const result = normalize({ cur: 4, chars: [null, 42, [], { name: '' }] }, makeDefault);
  assert.equal(result.chars[1], null);
  assert.equal(result.chars[2], null);
  assert.equal(result.chars[3].name, 'Лана');
  assert.equal(result.chars[4].name, 'Лана');
}
{
  const result = normalize(null, makeDefault);
  assert.equal(result.cur, 0);
  assert.equal(result.chars.length, 6);
  assert.equal(result.chars[0].name, 'Лана');
}
console.log('Save-data recovery tests passed (4 cases).');
