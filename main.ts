// THE SATURDAY GLOBE — EXTRA: 35 stories, 6 continents, one dense
// front page for Saturday 5 December 2026. The page is rendered at
// build time by generate.py (PIL, serif type) and committed as
// entry.png; this program copies it to the output directory.
// Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { copyFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
const dest = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');
copyFileSync(src, dest);
const bytes = statSync(src).size;
if (bytes > 1048576) console.error(`picture cap: entry.png is ${bytes} bytes, over 1 MiB`);
console.log(`wrote ${dest} (${bytes} bytes)`);
