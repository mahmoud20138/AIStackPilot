#!/usr/bin/env node
'use strict';
const { spawnSync } = require('node:child_process');
const path = require('node:path');
const candidates = process.platform === 'win32' ? [['py', '-3'], ['python3'], ['python']] : [['python3'], ['python']];
const check = 'import sys; sys.exit(0 if sys.version_info >= (3,10) else 1)';
const python = candidates.find(([exe, ...flags]) => spawnSync(exe, [...flags, '-I', '-c', check], {stdio:'ignore', timeout:5000, shell:false}).status === 0);
if (!python) {
  console.error('AIStackPilot requires Python 3.10+. Install it from https://www.python.org/downloads/ and retry.');
  process.exit(2);
}
const [exe, ...flags] = python;
const args = process.argv.slice(2);
const result = spawnSync(exe, [...flags, path.join(__dirname, '..', 'scripts', 'aiwa.py'), ...(args.length ? args : ['web'])], {stdio:'inherit', shell:false});
if (result.error) console.error('AIStackPilot:', result.error.message);
process.exit(result.status ?? (result.signal === 'SIGINT' ? 130 : 1));
