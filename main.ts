// Entry program for the make.fun news-image-20261127 bounty.
// The newspaper front page is rendered ahead of time by draw.py into
// entry.png; this program only places that file where the harness
// expects the deliverable. Node standard library only, no network.
import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const sourceImage = join(here, "entry.png");
const targetDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
const targetImage = join(targetDir, "entry.png");

if (!existsSync(sourceImage)) {
  throw new Error(`missing deliverable next to main.ts: ${sourceImage}`);
}
mkdirSync(targetDir, { recursive: true });
copyFileSync(sourceImage, targetImage);
const bytes = statSync(targetImage).size;
console.log(`entry.png -> ${targetImage} (${bytes} bytes)`);
