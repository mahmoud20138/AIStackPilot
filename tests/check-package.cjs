// Test only the published files, outside the checkout and without registry access.
const { execFileSync } = require('node:child_process');
const { mkdtempSync, rmSync } = require('node:fs');
const { tmpdir } = require('node:os');
const { join } = require('node:path');
const assert = require('node:assert/strict');
const dir = mkdtempSync(join(tmpdir(), 'aistackpilot-'));
function npm(...args) {
  return execFileSync(process.execPath, [process.env.npm_execpath, ...args,
    '--ignore-scripts', '--offline', '--no-audit', '--no-fund'], { encoding: 'utf8' });
}
try {
  const packed = JSON.parse(npm('pack', '--json', '--pack-destination', dir));
  const pack = Array.isArray(packed) ? packed[0] : Object.values(packed)[0];
  const files = pack.files.map(f => f.path);
  for (const name of ['SKILL.md', 'scripts/aiwa.py', 'scripts/dashboard.py',
    'scripts/starter.py', 'catalog/plugins.json', 'catalog/starter.json', 'bin/aistackpilot.cjs']) {
    assert.ok(files.includes(name), 'Missing ' + name);
  }
  assert.ok(!files.some(f => /^catalog\/(tools|repositories)\.json$/.test(f)), 'Old catalog still packaged');
  assert.ok(!files.some(f => /(^|\/)(\.env.*|\.npmrc|.*\.pem|.*\.key)$/i.test(f)));
  npm('install', '--prefix', dir, join(dir, pack.filename));
  const entry = join(dir, 'node_modules', 'aistackpilot', 'bin', 'aistackpilot.cjs');
  const help = execFileSync(process.execPath, [entry, '--help'],
    { cwd: dir, encoding: 'utf8', timeout: 30000 });
  assert.match(help, /install-skill/);
  const preview = execFileSync(process.execPath, [entry, 'list'],
    { cwd: dir, encoding: 'utf8', timeout: 30000 });
  assert.match(preview, /autopilot-kit/);
  assert.match(preview, /mcp-context7/);
  console.log(pack.filename, 'passed offline installation and CLI checks');
} finally {
  rmSync(dir, { recursive: true, force: true });
}
