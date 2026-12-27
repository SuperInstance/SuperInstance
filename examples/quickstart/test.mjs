// The quickstart prints what QUICKSTART.md says it prints.
import assert from "node:assert/strict";
import { execFile, execFileSync, spawn } from "node:child_process";
import { once } from "node:events";
import { mkdtempSync, readFileSync, symlinkSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { promisify } from "node:util";

const page = readFileSync(new URL("../../QUICKSTART.md", import.meta.url), "utf8");
const run = (file) => execFileSync(process.execPath, [file], { cwd: import.meta.dirname, encoding: "utf8", timeout: 20_000, env: { ...process.env, TMINUS_PORT: "18765" } });

for (const line of run("boat.mjs").trim().split("\n")) assert.ok(page.includes(line), `QUICKSTART.md does not show: ${line}`);

const crew = run("crew.mjs").trim().split("\n");
assert.ok(page.includes(crew[0]), `QUICKSTART.md does not show: ${crew[0]}`);
assert.match(crew[1], /^deckhand: hauling, \d\.\d s later$/);
// The two agents of the tutorial, copied from the page into files as a reader would.
const tutorial = readFileSync(new URL("../../docs/hello-world.md", import.meta.url), "utf8");
const [alpha, beta] = [...tutorial.matchAll(/```js\n(.*?)```/gs)].map((m) => m[1]);
const dir = mkdtempSync(join(tmpdir(), "hello-"));
symlinkSync(join(import.meta.dirname, "node_modules"), join(dir, "node_modules"), "junction");
writeFileSync(join(dir, "alpha.js"), alpha);
writeFileSync(join(dir, "beta.js"), beta);
const dispatcher = spawn(process.execPath, ["node_modules/@superinstance/tminus-dispatcher/src/index.js"], { cwd: dir, env: { ...process.env, TMINUS_HOST: "127.0.0.1" } });
try {
  await once(dispatcher.stdout, "data");
  const b = spawn(process.execPath, ["beta.js"], { cwd: dir });
  await new Promise((resolve) => b.stdout.on("data", (chunk) => String(chunk).includes("Listening for cues") && resolve()));
  const { stdout } = await promisify(execFile)(process.execPath, ["alpha.js"], { cwd: dir, timeout: 20_000 });
  assert.match(stdout, /✓ Beta says: "Hello from Alpha!" — task done!/);
} finally {
  dispatcher.kill();
}
console.log("The quickstart and the tutorial do what they say.");
