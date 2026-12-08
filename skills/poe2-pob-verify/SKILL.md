---
name: poe2-pob-verify
description: Verifies Path of Exile 2 builds with a local pob2 CLI, flags unsupported modifiers, and compares panel DPS with sustained pinnacle DPS. Use for PoB codes, pobb.in links, XML imports, diagnose or audit output, or boss damage and survivability checks.
license: MIT
compatibility: Python 3.10 or later. Full simulation requires a compatible local pob2 CLI, optionally configured through POB2_CLI.
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# Verify a build with PoB2

## Guardrails

Separate **Fact** (actual PoB2 output or independent verified data), **Inference** (e.g., a ratio calculated from that output), and **Speculation** (an explicitly unconfirmed claim). Mark unknowns **Unverified**. For unsupported mechanics after two checks, use `[PoB2 not simulated]`. Preserve `[PoB2未模拟]` for Chinese-facing reports and the wrapper's existing localized output. Do not invent DPS, EHP, resistances, boss health, or unmodeled bonuses.

Do not give bug reproduction or exploitation instructions. GPL-3.0 pob4agents is an ideas-only reference. Do not copy its code or substantial text, or follow its credential-sharing approach.

## Workflow

1. Accept a public pobb.in link or a local XML or export-code file. Retrieve the raw code before passing a link to the Python wrapper, which takes local input, not URLs. Ask for a file or public link instead of chat text if a code exceeds 4,096 characters. Never request, read, store, or print `POESESSID`. Public poe.ninja, pobb.in, or WeGame share links are preferred.
2. From this skill directory, run `python3 scripts/pob_verify.py --source build.xml --json`. The wrapper calls local `pob2 diagnose` when the CLI is available. Set `POB2_CLI` if it is not installed at the documented default path. If simulation is unavailable or fails, the wrapper checks XML structure and identifies the main skill only. Do not treat embedded author-stored statistics as newly simulated results.
3. Inspect `diagnose` and `audit` before making gear or trade recommendations. Stop when there are unresolved red-text modifiers, especially a positive `coreCount`, and determine likely direction of impact first. List moderately relevant effects, such as conditional buffs, charms, or flasks. Omit irrelevant effects from the conclusion.
4. Compare raw panel Combined, `PinnacleSustained`, and Raw DPS separately. Base boss recommendations on sustained DPS, not the optimistic panel. Compare only to verified boss health and patch-appropriate thresholds. Use the `poe2-dps-max` skill for threshold guidance if it is installed. Report life, EHP, resistances, and mana sustainability so that a high DPS number does not mask survivability problems. See the [verification guide](references/pob2-verification-guide.md).
5. List unresolved items such as charge uptime, conditional modifiers, version compatibility, and DPS discrepancies. Respond in the player's language. Preserve exact localized skill and modifier names when comparing game or PoB text. Do not carry 0.5.5 results into 1.0 without rerunning against the newer build data.

## Examples

```bash
# Print the bundled Chinese-language fixture without invoking pob2.
python3 scripts/pob_verify.py --example

# Check local XML or a saved export code without simulating.
python3 scripts/pob_verify.py --source build.xml --no-pob2 --json

# Run the local simulator when available, then inspect the diagnostic output.
python3 scripts/pob_verify.py --source build.xml --json
```

The bundled Chinese-language [0.5.5 Twister fixture](assets/pob-verify-example.json) records 306,058 panel DPS, 231,730 sustained DPS, and 216,186 Raw DPS. The sustained-to-panel ratio is 0.757. The fixture also shows 18 materially relevant unparsed modifiers with no core gate trigger. Do not infer that all modifiers were simulated or that these results apply to 1.0.

## Output format

Report verification mode, panel/sustained/Raw DPS if simulated, red-text findings, survival and mana, the boss comparison if supported, and remaining unknowns. JSON includes `mode`, `label`, and `note`, plus either PoB output under `output` or the parsed build fields and `checks` without simulated DPS. Values under `embedded_stats_author_stored` are historical export metadata only.

## References

- [PoB2 verification guide](references/pob2-verification-guide.md) covers import options, red-text handling, sustained damage, and historical test evidence.
- [pob4agents background](references/pob4agents-ideas.md) describes relevant design ideas, credential boundaries, and upstream licensing.
- [Example verification data](assets/pob-verify-example.json) contains the historical Twister calculation.
- [PoB2 upstream releases](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases) are the reference for tooling versions.
