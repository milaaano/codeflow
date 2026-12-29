#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';
import { parseArgs } from 'node:util';

const usage = 'codeflow init [target] [--agent codex|claude|both] [--dry-run] [--merge-instructions]';

function inspect(file, directory = false) {
  const stat = fs.lstatSync(file, { throwIfNoEntry: false });
  if (!stat) return false;
  if (stat.isSymbolicLink()) throw Error(`Refusing symbolic link: ${file}`);
  if (!(directory ? stat.isDirectory() : stat.isFile())) throw Error(`Incompatible path: ${file}`);
  return true;
}

function checkParents(file) {
  const parent = path.dirname(file);
  if (parent !== file) {
    checkParents(parent);
    inspect(parent, true);
  }
}

function keepsWorkflowLocal(root) {
  const file = path.join(root, 'workflow/project.md');
  checkParents(file);
  return inspect(file) && fs.readFileSync(file, 'utf8').split(/\r?\n/).includes('- Workflow visibility: local');
}

function plan(root, files, agent, merge) {
  const actions = [];
  for (const [name, content] of Object.entries(files)) {
    if (agent === 'codex' && (name.startsWith('.claude/') || name === 'CLAUDE.md')) continue;
    if (agent === 'claude' && name.startsWith('.agents/')) continue;
    const file = path.resolve(root, name);
    if (path.isAbsolute(name) || name.split('/').includes('..')) throw Error(`Invalid destination: ${name}`);
    checkParents(file);
    const old = inspect(file) ? fs.readFileSync(file) : null;
    let data = Buffer.from(content);
    let action;
    if (name === 'AGENTS.md' && keepsWorkflowLocal(root)) {
      // Keep private workflow paths out of the shared project instructions.
      action = old ? 'preserve' : 'create';
      data = old ?? Buffer.from('# Project guidance\n');
    } else if (!old) action = 'create';
    else if (old.equals(data)) action = 'same';
    else if (['AGENTS.md', 'CLAUDE.md'].includes(name)) {
      const current = new TextDecoder('utf-8', { fatal: true }).decode(old).replaceAll('\r\n', '\n');
      if (('\n' + current + '\n').includes('\n' + content)) {
        action = 'integrated';
        data = old;
      } else if (merge) {
        if (fs.lstatSync(file).nlink !== 1) throw Error('Refusing to append to hard link: ' + file);
        action = 'append';
        data = Buffer.concat([old, Buffer.from('\n\n'), data]);
      } else {
        action = 'conflict';
        console.log(`Proposed addition to ${name}:\n${content}`);
      }
    } else if (['workflow/project.md', 'workflow/project-plan.md', 'workflow/architecture.md',
                'workflow/build-plan.md', 'workflow/history.md'].includes(name)) {
      action = 'preserve';
      data = old;
    } else action = 'conflict';
    actions.push({ name, file, old, data, action });
  }
  return actions;
}

function install() {
  const { positionals, values } = parseArgs({
    allowPositionals: true,
    options: {
      agent: { type: 'string', default: 'both' },
      'dry-run': { type: 'boolean' },
      'merge-instructions': { type: 'boolean' },
      help: { type: 'boolean', short: 'h' },
    },
  });
  if (values.help) {
    console.log(usage + '\n--merge-instructions approves appending guidance to existing AGENTS.md or CLAUDE.md');
    return 0;
  }
  const [command, target = '.'] = positionals;
  const { agent } = values;
  if (command !== 'init' || positionals.length > 2 || !['codex', 'claude', 'both'].includes(agent))
    throw Error(usage);
  let root = path.isAbsolute(target) ? path.parse(target).root : process.cwd();
  for (const part of target.split(path.sep)) {
    root = path.resolve(root, part);
    inspect(root, true);
  }
  const payload = JSON.parse(fs.readFileSync(new URL('./payload.json', import.meta.url), 'utf8'));
  const actions = plan(root, payload.files, agent, values['merge-instructions']);
  for (const { action, name } of actions) console.log(action, name);
  if (actions.some(item => item.action === 'conflict')) {
    throw Error('No changes. Review conflicts against a fresh temporary install. ' +
      'Use --merge-instructions to approve appending only entry instructions.');
  }
  if (values['dry-run']) {
    console.log('Preview only. No changes in', root);
    return 0;
  }
  for (const { file, action, old, data } of actions) {
    if (!['create', 'append'].includes(action)) continue;
    checkParents(file);
    fs.mkdirSync(path.dirname(file), { recursive: true });
    if (action === 'create') fs.writeFileSync(file, data, { flag: 'wx' });
    else {
      inspect(file);
      const fd = fs.openSync(file, fs.constants.O_RDWR | fs.constants.O_NOFOLLOW);
      try {
        if (fs.fstatSync(fd).nlink !== 1 || !fs.readFileSync(fd).equals(old)) throw Error(`File changed during install: ${file}`);
        fs.writeFileSync(fd, data.subarray(old.length));
      } finally {
        fs.closeSync(fd);
      }
    }
  }
  for (const { file, data } of actions) {
    checkParents(file);
    if (!inspect(file) || !fs.readFileSync(file).equals(data)) throw Error(`Verification failed: ${file}`);
  }
  console.log(`Verified Codeflow ${payload.version} in ${root}`);
  if (agent !== 'claude') console.log('Codex: $onboard (new) or $adopt (existing)');
  if (agent !== 'codex') console.log('Claude Code: /onboard (new) or /adopt (existing)');
  console.log('Draft each plan before review. Run intent, design project, plan build, then feature <id>.');
  return 0;
}

try {
  process.exitCode = install();
} catch (error) {
  console.error('codeflow:', error.message);
  process.exitCode = 1;
}
