// A depth sounder and a tide are cells. So is the question a skipper asks of them.
import { QuiltEngine, parseSheet } from "@superinstance/quilt-core";

const boat = new QuiltEngine("wheelhouse");
boat.loadSheet(parseSheet(`
id: wheelhouse
cells:
  - { id: sounder, kind: value, value: 14.2 }
  - { id: draft, kind: value, value: 2.1 }
  - { id: margin, kind: value, value: 1.5 }
  - { id: under_keel, kind: formula, expr: "sounder - draft" }
  - { id: call, kind: formula, expr: "under_keel < margin ? 'TURN OUT' : 'steady as she goes'" }
`));

// The bottom comes up. Nobody asks the last two cells to recalculate.
for (const depth of [14.2, 6.8, 3.4]) {
  await boat.set("sounder", depth);
  const under = (await boat.get("under_keel")).data;
  const call = (await boat.get("call")).data;
  console.log(`sounder ${depth.toFixed(1)} m   under the keel ${under.toFixed(1)} m   ${call}`);
}
