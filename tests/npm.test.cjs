const test = require('node:test');
const assert = require('node:assert/strict');
const path = require('node:path');
const { spawnSync } = require('node:child_process');
const cli = path.join(__dirname, '..', 'bin', 'aistackpilot.cjs');
function run(...args) { return spawnSync(process.execPath, [cli, ...args], {encoding:'utf8', timeout:30000}); }
test('CLI delegates help to Python without installing tools', () => {
  const r = run('--help'); assert.equal(r.status,0,r.stderr); assert.match(r.stdout,/install-skill/);
});
test('invalid commands return a nonzero status', () => {
  const r = run('invalid-command'); assert.equal(r.status,2,r.stderr);
});
test('npm manifest has a CLI and no install lifecycle scripts', () => {
  const p = require('../package.json'); assert.equal(p.bin.aistackpilot,'bin/aistackpilot.cjs');
  for (const key of ['preinstall','install','postinstall','prepare']) assert.equal(p.scripts?.[key],undefined);
});
