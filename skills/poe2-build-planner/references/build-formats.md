# Build Planner and PoB2 formats

The file path and import steps were checked against the mmoexp PoB2 guide
on 2026-12-08. The 1.0 templates were not available in that snapshot.

## In-game Build Planner

- Download an existing `.build` file from its author or a build site,
  such as Mobalytics. The planner script does not generate this file.
- On Windows, copy the file into `Documents\My Games\Path of Exile 2\BuildPlanner\`.
- Press P to open the passive tree, select the Build Planner icon in the
  upper left, then choose the imported build. The allocation is highlighted
  in blue.
- A 0.5 build may not import in 1.0 after passive-tree changes to critical
  nodes, clustered sockets, and the Duelist and Shadow regions. Use an
  updated file once one is available.

## PoB2 export codes

- In PoB2, use File → Share → Copy code to copy the base64 build code, or
  share the pobb.in link. Paste the URL or code in Import/Export to load it.
- For codes longer than 4,096 characters, share a file or a pobb.in link
  instead of pasting them into chat.
- The local PoB2 CLI v0.1.10 could load an export to calculate DPS. If
  direct URL loading is unavailable, obtain the public raw export from
  `https://pobb.in/pob/<code>` or use a supplied file, then load it with
  `pob2 load @filename`.

## Gear and passive-tree templates

- Place a `.filter` in the game's user data folder, separate from the
  `BuildPlanner` subfolder. See the `poe2-filter-regex` skill.
- The [PoE 2 Ref passive tree](https://poe2ref.com/passive-tree) can share
  allocations by link and can import PoB codes with matching node IDs.
- After choosing class, ascendancy, main skill, and budget, verify the
  three gear tiers and document the skill and gear swap levels.

## Tools

- [Path of Building 2 releases](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases)
- [pobb.in](https://pobb.in/)
- [PoBR browser project](https://github.com/ackness/pobr)
