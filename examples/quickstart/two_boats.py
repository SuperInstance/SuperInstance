"""Two boats out of range of each other, one shared list. Nobody is in charge, and both come home with the same page."""

from smartcrdt import ORMap

eileen, nora = ORMap(), ORMap()
eileen.put("string 1", "hauled", node="eileen")
nora.put("string 2", "hauled", node="nora")
nora.put("string 3", "soaking until noon", node="nora")

# Back in range. Either may go first, and a repeated message does no harm.
eileen.merge(nora)
nora.merge(eileen)
nora.merge(eileen)

for string in ("string 1", "string 2", "string 3"):
    assert eileen.get(string) == nora.get(string)
    print(string, "-", eileen.get(string))
