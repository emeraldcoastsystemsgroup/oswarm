#!/usr/bin/env node
/* CHANGE LOG
 * SEQ | AUTHOR | DESCRIPTION
 * 1 | maintainer@emeraldcoastsystemsgroup.com | Exercise an unpacked published Orbit computer-link module against an owned disposable server. Enrol a fixture, read its profile and poll with control disabled; preserve only nonsecret protocol results.
 */
'use strict';
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const crypto = require('node:crypto');

async function main() {
  const base = process.env.OSWARM_PROOF_BASE;
  if (!/^http:\/\/127\.0\.0\.1:3897[12]$/.test(base || '')) throw Error('use an owned acceptance server on port 38971 or 38972');
  const session = process.env.OSWARM_PROOF_SESSION;
  const root = path.resolve(process.env.ORBIT_PACKAGE_DIR || '');
  if (!session || !process.env.ORBIT_PACKAGE_DIR) throw Error('supply a disposable session and unpacked published package directory');
  const pkg = JSON.parse(fs.readFileSync(path.join(root, 'package.json'), 'utf8'));
  const { enrollThisComputer, CommandLoop } = require(path.join(root, 'dist/main/computer-link.js'));
  const directory = fs.mkdtempSync(path.join(os.tmpdir(), 'orbit-release-proof-'));
  const checks = [];
  let loop;
  const check = (name, passed) => { checks.push({ name, passed: !!passed }); if (!passed) throw Error(name); };
  try {
    const sessionFetch = (url, options) => fetch(url, { ...options, headers: { ...options.headers, authorization: 'Bearer ' + session } });
    const file = await enrollThisComputer(base, directory, sessionFetch, { name: 'Public release acceptance', machine: crypto.randomBytes(32).toString('hex') });
    const credentials = JSON.parse(fs.readFileSync(file, 'utf8'));
    check('published Orbit enrols on the published server', !!credentials.node_id && !!credentials.token);
    check('fixture credential file is private', (fs.statSync(file).mode & 0o777) === 0o600);
    let profile = false, polled = false;
    const realFetch = async (url, options) => {
      const response = await fetch(url, options);
      if (url.endsWith('/profile')) profile = response.ok;
      if (url.endsWith('/commands/next')) { polled = response.ok; loop.stop(); }
      return response;
    };
    loop = new CommandLoop({ credentials, fetchImpl: realFetch, name: () => 'Public release acceptance',
      allowed: () => false, version: () => pkg.version, onEvent: () => {},
      run: async () => { throw Error('no desktop command is authorized in this protocol check'); } });
    const timer = setTimeout(() => loop.stop(), 45000);
    try { await loop.start(); } finally { clearTimeout(timer); }
    check('published Orbit reads its real server profile', profile);
    check('published Orbit polls the real command queue with control disabled', polled);
    process.stdout.write(JSON.stringify({ version: pkg.version, status: 'passed',
      scope: 'Linux x64 published npm module: enrolment, private credential, profile and idle polling; desktop control disabled; no Electron or application workflow qualification', checks }) + '\n');
  } finally {
    loop?.stop();
    fs.rmSync(directory, { recursive: true, force: true });
  }
}
main().catch(error => { console.error(error.message); process.exitCode = 1; });
