# QUICKSTART — SuperInstance in 5 Minutes

> *Four small programs, one coffee. Each does one real thing, and CI runs all four, so this page stays true.*

You need [Node.js](https://nodejs.org) 22 or later for the first two and Python 3.10 or later for the rest.

```bash
git clone --depth 1 https://github.com/SuperInstance/SuperInstance
cd SuperInstance/examples/quickstart
npm install
```

---

## 🕐 30 Seconds — A boat made of cells

```bash
node boat.mjs
```

```
sounder 14.2 m   under the keel 12.1 m   steady as she goes
sounder 6.8 m   under the keel 4.7 m   steady as she goes
sounder 3.4 m   under the keel 1.3 m   TURN OUT
```

The depth sounder is a cell. So is the question a skipper asks of it. When the bottom comes up, nobody tells the last cell to recalculate. That is
the whole idea of [quilt](https://github.com/SuperInstance/quilt): the spreadsheet you already know, with a boat in it. Open
[`boat.mjs`](examples/quickstart/boat.mjs), change the draft, and run it again. (It is a toy. Keep a lookout.)

## 🕐 1 Minute — Two agents and a beat

```bash
node crew.mjs
```

```
skipper:  stand by the winch, in 3 beats
deckhand: hauling, 2.0 s later
```

Nobody shouts "now!" on a good crew. The skipper gives warning, the deckhand gets ready, and it happens on the beat. The
[t-minus dispatcher](https://github.com/SuperInstance/tminus-dispatcher) does that for agents. [`crew.mjs`](examples/quickstart/crew.mjs) starts one,
puts two agents aboard, and cleans up after itself. To build it yourself, step by step: [the 15-minute tutorial](docs/hello-world.md).

## 🕐 3 Minutes — An agent that keeps its own log

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install superinstance
python logbook.py
```

```
- [2026-12-23T23:13:27.486671] [engine] Cleared kelp from the port intake
```

Now open `logbook/mate/MEMORY.md`. The memory is a text file. You can read it, correct it, and put it in git, and the agent will be the same one
tomorrow.

## 🕐 5 Minutes — Two boats, out of range

```bash
pip install git+https://github.com/SuperInstance/SmartCRDT
python two_boats.py
```

```
string 1 - hauled
string 2 - hauled
string 3 - soaking until noon
```

Two boats, each writing in its own copy, no signal between them. Back in range they swap pages, in any order and as often as they like, and both end
up with the same list. Nobody was in charge. [SmartCRDT](https://github.com/SuperInstance/SmartCRDT) is where that comes from.

---

## 🎉 You're In

| Next | Why |
|----------|-----|
| [`ONBOARDING.md`](ONBOARDING.md) | How the fleet thinks and works |
| [quilt](https://github.com/SuperInstance/quilt) | The grid runtime. Run it. Break it. Fix it. |
| [telltape](https://github.com/SuperInstance/telltape) | Watches a camera, and writes down only what changed |
| [jacquard](https://github.com/SuperInstance/jacquard) | Agents propose, a small kernel decides, everything replays |
| [`PACKAGES.md`](PACKAGES.md) | What you can install, and from where |
| [`ROADMAP.md`](ROADMAP.md) | Where the fleet is headed |

**Installing something else from this account?** Use a name from [`PACKAGES.md`](PACKAGES.md). Some names you might guess, such as `pincher` and
`flux-core` on crates.io or `plato-sdk` on PyPI, belong to other people.

We once had [a quickstart with a whole fleet in it](docs/archive/QUICKSTART-the-dream.md). None of it was built, but it knows where we are going.

---

*Thank you for being here. The right moment is now.*
