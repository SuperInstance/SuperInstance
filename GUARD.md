# Additions-only guard — flagship rule

This repo is the flagship. It grows by addition.

**Rule:** no change may delete more than 20 files unless it is a deliberate,
owner-approved restructuring carrying the marker `ALLOW-LARGE-DELETION`
(in the PR title/body, or in the commit message for a direct push).

Why: on 2026-12-27 a catalog commit (5110d42) silently deleted 654 files /
191,446 lines — README, GREENHORN.md, STANDARDS.md, RECIPES/, docs/, assets/
and ~90 more top-level entries — while adding catalog cards. The restoration
re-added every missing file from pre-strip commit 6680b1e on top of the
catalog layer, which was kept exactly as-is.

Enforcement: `.github/workflows/anti-strip.yml` fails any PR (and any push
to main it can diff) that deletes more than 20 files without the marker.
Catalog work regenerates catalog files; it never prunes the rest of the ship.
