# Build a Two-Agent Coordination System in 15 Minutes

## TL;DR

You'll build two agents — **Alpha** (the boss) and **Beta** (the worker) — that coordinate through a central dispatcher using t-minus cues. Alpha sends a cue, Beta receives it, prepares, fires, and reports back. Real distributed agent orchestration in under 50 lines per agent.

## Prerequisites

- **Node.js 18+**
- **npm**
- Two terminal windows (or tmux)

## Setup

```bash
# Create a project folder
mkdir hello-tminus && cd hello-tminus
npm init -y

# Install the dispatcher and client SDK
npm install @superinstance/tminus-dispatcher @superinstance/tminus-client
```

## Part 1: Start the Dispatcher

The dispatcher is the central hub. All agents connect to it via WebSocket.

```bash
TMINUS_HOST=127.0.0.1 node node_modules/@superinstance/tminus-dispatcher/src/index.js
```

You should see:

```
║  WS/REST : ws://127.0.0.1:8765            ║
```

Leave this running. Open a new terminal for the next steps.

## Part 2: Agent Alpha — The Requester

Create `agent-alpha.js`:

```js
const { TminusClient } = require('@superinstance/tminus-client');

const client = new TminusClient('ws://localhost:8765');

async function main() {
  // 1. Connect to the dispatcher
  await client.connect();
  console.log('✓ Connected');

  // 2. Register this agent
  const reg = await client.register('alpha', { timbre: 'direct', frequency: 1.0 });
  console.log(`✓ Registered as ${reg.agent_id}`);

  // 3. Subscribe to the "hello" phase group
  await client.subscribe('hello');
  console.log('✓ Subscribed to phase group "hello"');

  // 4. Find beta, and give it two beats' warning (a beat is half a second)
  const { agents } = await (await fetch('http://localhost:8765/agents')).json();
  const beta = agents.find((a) => a.name === 'beta' && a.connected);
  console.log('\n→ Sending cue to beta...');
  await client.cue(beta.id, 2, 'hello', { task: 'greet', message: 'Hello from Alpha!' });
  console.log('✓ Cue sent');

  // 5. Wait for beta to cue us back
  const reply = await client.awaitCue(15000);
  console.log(`\n✓ ${reply.payload.reply}`);
  client.disconnect();
}

main().catch(console.error);
```

**Line by line:**

- `new TminusClient(url)` — creates a client pointing at the dispatcher. That's it.
- `connect()` — opens the WebSocket, resolves when connected.
- `register(name, opts)` — tells the dispatcher who this agent is. Returns an `agent_id`.
- `subscribe('hello')` — joins the `"hello"` phase group so it can send/receive cues in that group.
- `GET /agents` — lists who is here. Names are for people; a cue goes to an agent's `id`, which is new each time it registers.
- `cue(targetId, offset, phaseGroup, payload)` — sends a t-minus cue to that agent. Offset `2` means "act in two beats."
- `awaitCue()` — resolves on the next cue sent to us. Beta answers in the same way it was asked.

## Part 3: Agent Beta — The Worker

Create `agent-beta.js`:

```js
const { TminusClient } = require('@superinstance/tminus-client');

const client = new TminusClient('ws://localhost:8765');

async function main() {
  // 1. Connect and register
  await client.connect();
  const reg = await client.register('beta', { timbre: 'warm' });
  console.log(`✓ Registered as ${reg.agent_id}`);

  // 2. Subscribe to the "hello" phase group
  await client.subscribe('hello');
  console.log('✓ Listening for cues...');

  // 3. Wait for a cue
  const cue = await client.awaitCue();
  console.log(`\n← Cue received! Task: ${cue.payload?.task}`);
  console.log(`  Message: ${cue.payload?.message}`);
  console.log(`  State: ${client.state}`); // "cued"

  // 4. The two beats are for getting ready. Then the dispatcher says PRIMED, and we fire
  await new Promise((resolve) => client.once('primed', resolve));
  await client.fire();
  console.log(`✓ Firing! State: ${client.state}`); // "firing"

  // 5. Do the actual work
  const result = `Beta says: "${cue.payload?.message}" — task done!`;
  console.log(`  Result: ${result}`);

  // 6. Report completion to the dispatcher, and cue whoever asked
  await client.report('ok', 'hello', 1);
  await client.cue(cue.source, 1, 'hello', { reply: result });
  console.log('✓ Reported complete. Disconnecting.');

  client.disconnect();
  process.exit(0);
}

main().catch(console.error);
```

**Line by line:**

- `awaitCue()` — returns a Promise that resolves when this agent receives a cue. Takes an optional timeout (default 30s).
- `primed` — the countdown has reached zero. Firing before it is refused.
- `fire()` — tells the dispatcher "I'm executing now." Moves state from `primed` → `firing`.
- `report(result, phaseGroup, durationBeats)` — sends the outcome back. `result` is a freeform string (`'ok'`, `'fail'`, etc.).

## Part 4: Run Them Together

You need three terminals:

```bash
# Terminal 1 — Dispatcher (already running from Part 1)
TMINUS_HOST=127.0.0.1 node node_modules/@superinstance/tminus-dispatcher/src/index.js

# Terminal 2 — Start Beta first (so it's listening before Alpha cues)
node agent-beta.js

# Terminal 3 — Start Alpha
node agent-alpha.js
```

**Expected output — Beta:**

```
✓ Registered as beta_my1achme
✓ Listening for cues...

← Cue received! Task: greet
  Message: Hello from Alpha!
  State: cued
✓ Firing! State: firing
  Result: Beta says: "Hello from Alpha!" — task done!
✓ Reported complete. Disconnecting.
```

**Expected output — Alpha:**

```
✓ Connected
✓ Registered as alpha_my1acie2
✓ Subscribed to phase group "hello"

→ Sending cue to beta...
✓ Cue sent

✓ Beta says: "Hello from Alpha!" — task done!
```

## Part 5: What Just Happened?

Every agent goes through the same lifecycle:

```
  OFFLINE → REGISTERED → LISTENING → CUED → PRIMED → FIRING → COMPLETE
                                        ↑        │
                                        └────────┘  (offset ≤ 0 skips CUED)
```

Here's the sequence that just played out:

```
 Alpha                    Dispatcher                    Beta
   │                         │                          │
   ├── REGISTER ────────────►│◄───────── REGISTER ─────┤
   │                         │                          │
   ├── SUBSCRIBE "hello" ──►│◄───────── SUBSCRIBE ────┤
   │                         │                          │
   ├── CUE(beta, 2) ───────►│                          │
   │                         ├── CUED ────────────────►│
   │                         │                          │
   │                         ├── PRIMED ──────────────►│
   │                         │◄───────── FIRE ─────────┤
   │                         │                          │
   │                         │◄───────── REPORT(ok) ───┤
   │                         │◄──────── CUE(alpha, 1) ──┤
   │◄── CUED ───────────────┤                          │
   │                         │                          │
```

The key insight: **Alpha doesn't call Beta directly.** It sends a cue through the dispatcher. The dispatcher handles routing, timing, and state tracking. Neither agent needs to know the other's address: the dispatcher knows who is aboard.

The `offset` parameter is where the magic lives. We used `2`, a countdown: the agent hears early and acts on the beat. `0` means now, and a negative offset says "you should have started already". Both skip CUED and arrive as PRIMED.

## Part 6: Next Steps

- **Add more agents** — subscribe them to the same phase group and watch them coordinate.
- **Try different offsets** — `cue(beta.id, -2, 'hello', {...})` tells Beta that it is two beats late.
- **Chain phases** — use multiple phase groups (`hello`, `process`, `respond`) to build multi-step workflows.
- **Connect to Fleet Vector API** — have agents query semantic knowledge before acting:
  ```js
  const res = await fetch('https://fleet-vector-api.casey-digennaro.workers.dev/search', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ query: 'relevant topic', topK: 3 })
  });
  ```
- **Build something real** — a multi-agent research pipeline, a coordinated deployment system, or an orchestra of agents that harmonize on complex tasks.

That's it. You just built distributed agent coordination. Go make something.
