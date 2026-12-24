# Getting Started with SuperInstance

> You've read the [README](./README.md) — the night at The Tap, the crab and the shell, the reef growing a room. This page is the hands: install the client, start a dispatcher, and put your first agent on the wire. When the protocol comes alive under you, that's the room humming.

> **Before the wiring, the habit.** New to how the fleet *thinks*, not just how it connects? Read **[The Quilt Way](https://github.com/SuperInstance/AI-Writings/blob/main/THE-QUILT-WAY.md)** first (five minutes), then come back for the hands. And before you run *big* work, read **The way the fleet works now** near the bottom of this page — it will save you an hour.

## The Hands

1. **[QUICKSTART.md](./QUICKSTART.md)** — four small programs in five minutes: a boat made of cells, two agents on a beat, an agent with a logbook,
   two boats out of range. Start here.
2. **[Build a two-agent system](./docs/hello-world.md)** — fifteen minutes, every line explained. The dispatcher in one terminal, an agent in each of two
   others.

The life of an agent on the wire is always the same: **register → subscribe → cued → primed → fire → report**. The
[client's README](https://github.com/SuperInstance/tminus-client) lists every call and every event.

## Explore the Fleet API

The Fleet Vector API is deployed and indexed with 1,000+ crates.

```bash
# Search crates semantically
curl -X POST https://fleet-vector-api.casey-digennaro.workers.dev/search \
  -H "Content-Type: application/json" \
  -d '{"query": "web framework", "topK": 5}'

# Get index stats
curl https://fleet-vector-api.casey-digennaro.workers.dev/stats
```

Use these endpoints to let agents discover tools, libraries, or data at runtime.

## The way the fleet works now — read this before you build big

The steps above are the local protocol. The *fleet* runs a layer up, and it's worth knowing on day one:

- **You are always in a quilt.** Every gate you draw is a *porting* of a messy neighborhood into one clean line — true to you until reality shades it, at which point you *decompose* until the fault has an address and build the cell you were missing. Carry evidence, not verdicts (**Law 6**). Buy reach where you're blind (**Law 7**). The whole habit: **[The Quilt Way](https://github.com/SuperInstance/AI-Writings/blob/main/THE-QUILT-WAY.md)**.
- **The fishing-fleet pattern.** Big work runs as a *captain* (a capable model in a keyed session) directing a *crew* of cheap-model workers — the captain judges and routes, the crew hauls the volume. Recipe: the **[fishing-fleet skill](https://github.com/SuperInstance/AI-Writings/blob/main/.claude/skills/fishing-fleet/SKILL.md)**. Two things that will save you an hour: **a fresh session picks up rolled API keys** (a running session keeps its stale ones), and **a crew session must be created with `source_url` set to the repo it will push to**, or its `git push` returns 403.
- **The marks are the memory.** There is no shared memory across sessions. Instead every move lands as a commit with an honest message — a *time-capsule* — and the append-only ledger (`situations/dispatch-ledger.csv` in [AI-Writings](https://github.com/SuperInstance/AI-Writings)) records each decision. The next agent reads the marks by *context*, not memory. A booked scar beats a covered result.
- **The oracles.** [JEV](https://typesafe.ai) (`POST api.typesafe.ai/v1/systemone`) is the referee: a *decomposing fold* localizes which part of a claim is weakest (trust the **ranking**, not the confidence level). [Moth](https://mothquantum.com) is the un-gameable dice — real quantum draws (Bell witness above the classical bound) so nobody can steer a curriculum or an adversary.
- **Reusable tools — don't reinvent.** Import them: [`labs/jev-fold`](https://github.com/SuperInstance/AI-Writings/tree/main/labs/jev-fold) (the decomposing fold), [`labs/weakest-claim`](https://github.com/SuperInstance/AI-Writings/tree/main/labs/weakest-claim) (audit a guarantee + a quantum adversary — built *on* jev-fold), [`labs/quantum-fx`](https://github.com/SuperInstance/AI-Writings/tree/main/labs/quantum-fx) (Moth's engines wrapped), [`labs/qd-arena`](https://github.com/SuperInstance/AI-Writings/tree/main/labs/qd-arena) (beyond-GAN quality-diversity). Build the better tool *on top of* the working one.
- **How a repo comes into being.** See **[Syzygy](https://github.com/SuperInstance/Syzygy)**: one seed diffused into a working kernel cut by cut, each shard leaving a hash-mark (`docs/marks/`) for the next shipwright. That is the shape of building here — seed → proof-of-concept → mark → the next agent continues from context. Quilts inside quilts; there is no outside.

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `Connection refused` on ws://localhost:8765 | The dispatcher isn't running. [Start it](./docs/hello-world.md#part-1-start-the-dispatcher). |
| `AGENT_NOT_FOUND` on a cue | A cue goes to an agent's `id`, not its name. `curl localhost:8765/agents` lists who is aboard. |
| An agent never hears its cue | Wait for `cued` if the offset is 1 or more, and for `primed` if it is 0 or less. |
| Other machines can reach the dispatcher | It listens on every address unless you set `TMINUS_HOST=127.0.0.1`. It has no password, so set that. |

## Next Steps

1. **Protocol details** — read the `tminus-dispatcher` README for the full WebSocket protocol spec.
2. **Semantic crate search** — integrate the Fleet Vector API (`POST /search`) into your agents for tool discovery.
3. **Python** — `pip install superinstance` for agents that keep their memory in text files, `pip install cocapn` for the
   async fleet engine. [PACKAGES.md](./PACKAGES.md) lists the rest.
4. **Build something** — open a PR or share what you made.
5. **Meet the flagship generation** — [quilt](https://github.com/SuperInstance/quilt) (the grid IS the runtime), [plainsong](https://github.com/SuperInstance/plainsong) (text notation → MIDI), [crab-traps](https://github.com/SuperInstance/crab-traps) (every catch lays a brick in THE REEF), the [elephant](https://github.com/SuperInstance/elephant) (the room-temperature sense), [OpenConstruct](https://github.com/SuperInstance/OpenConstruct) (rooms whose layout IS the prompt). The [README](./README.md) tells their story.
