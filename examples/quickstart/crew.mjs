// Two agents and a beat. The skipper gives three beats' warning; the deckhand is ready when it lands.
import { once } from "node:events";
import { spawn } from "node:child_process";
import { createRequire } from "node:module";
import { TminusClient } from "@superinstance/tminus-client";

console.debug = console.info = () => {};
const log = console.log;
console.log = () => {}; // The client logs every message. Remove this line to watch the wire.

const port = process.env.TMINUS_PORT ?? "8765";
const dispatcher = spawn(process.execPath, [createRequire(import.meta.url).resolve("@superinstance/tminus-dispatcher")], {
  env: { ...process.env, TMINUS_PORT: port, TMINUS_HOST: "127.0.0.1" },
});
await once(dispatcher.stdout, "data");

try {
  const url = `ws://127.0.0.1:${port}`;
  const skipper = new TminusClient(url);
  const deckhand = new TminusClient(url);
  await skipper.connect();
  await deckhand.connect();
  await skipper.register("skipper");
  const { agent_id } = await deckhand.register("deckhand");
  await skipper.subscribe("haul");
  await deckhand.subscribe("haul");

  deckhand.on("cued", (cue) => log(`skipper:  ${cue.payload.task}, in ${cue.offset_beats} beats`));
  const primed = once(deckhand, "primed");
  const sent = Date.now();
  await skipper.cue(agent_id, 3, "haul", { task: "stand by the winch" });

  await primed;
  await deckhand.fire();
  await deckhand.report("success", "haul", 1);
  log(`deckhand: hauling, ${((Date.now() - sent) / 1000).toFixed(1)} s later`);
  skipper.disconnect();
  deckhand.disconnect();
} finally {
  dispatcher.kill();
}
