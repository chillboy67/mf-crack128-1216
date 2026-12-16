// Entry wrapper: the graded program is main.py (Python, per the spec);
// this file only forwards stdin/stdout to it.
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const r = spawnSync('python3', [join(here, 'main.py')], { stdio: 'inherit' });
process.exit(r.status ?? 1);
