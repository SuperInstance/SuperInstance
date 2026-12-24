"""An agent that keeps its own log, in files that you can open and read."""

from superinstance import Agent

mate = Agent("mate", memory_dir="logbook")
mate.remember("Cleared kelp from the port intake", "engine")
mate.remember("Good bottom in twelve fathoms, north side", "grounds")

# A new process, a new day: the same mate.
print(Agent("mate", memory_dir="logbook").recall("intake"))
