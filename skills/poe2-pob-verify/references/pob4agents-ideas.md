# pob4agents design background

- Repository: [exilemoulei/pob4agents](https://github.com/exilemoulei/pob4agents)
- Author: exilemoulei on GitHub and 流放降臨-某雷 on Bilibili
- License: GPL-3.0
- Evidence snapshot: GitHub Contents and trees APIs on 2026-12-08. No third-party code or installer was executed. The snapshot recorded 286 stars and 26 forks. Its PoE2 CLI was v0.1.10 (2026-12-07) with pre-launch 1.0 adaptation, not verified 1.0 compatibility.

## What the project contains

The repository provides separate tools for both games. The PoE1 `pob` is a Python CLI targeting PathOfBuildingCommunity/PathOfBuilding (3.30). The PoE2 `pob2` is a TypeScript monorepo targeting PathOfBuildingCommunity/PathOfBuilding-PoE2, with stated support for PoE2 0.5.5+ and work on the 1.0 data structure starting in v0.1.7.

| Game | Upstream skill path | Skill name |
|---|---|---|
| PoE1 | `poe1/cli/src/pob_cli/skill/SKILL.md` | `pob-poe1` |
| PoE2 | `poe2/skill/SKILL.md` | `pob-poe2` |

## Reusable design ideas

1. Keep practical commands and guardrails in the skill entry point and load detailed references only when needed.
2. Use real simulator output for numerical claims. Mark unsupported results `[PoB2 not simulated]` (Chinese: `[PoB2未模拟]`) after two checks, and report only what the evidence supports.
3. Review red-text modifiers from `diagnose` before making gear or market recommendations.
4. For Trade2, distinguish fixed-price `securable` listings from whisper-based negotiation.
5. Consider credential-free public WeGame shares, language-prefixed PoB links, and a single source of truth for exact localized modifiers.
6. For data-update tooling, consider explicit update checks, Ed25519 signatures, SHA-256 integrity checks, resumable downloads, and backoff on 429 responses. Do not treat this as a recommendation to run upstream bootstrap scripts.
7. Keep the PoE1 and PoE2 toolchains separate. The PoE1 skill's validation route uses `pob ground`, `pob data`, or `pob research`, and does not establish a PoE2 result.

## Out of scope for reuse

- The PoE1 CLI, Lua data model, skill instructions, and references do not apply to PoE2. Do not import assumptions about timeless jewels, tattoos, the Pantheon, bandits, the crafting bench, or Harvest from PoE1. Verify shared item names in the relevant game and patch.
- The PoE1 trade workflow and PoEDB scraper are not equivalent to PoE2 Trade2 and PoE2DB.
- The old Python implementation at `poe2/deprecated/oracle/` is deprecated.
- Do not ask players to run unreviewed upstream installation scripts or pipe them directly to a shell.

## Credentials and licensing

Do not follow upstream instructions that rely on sharing a session cookie with an agent. `POESESSID` and equivalent cookies are account credentials. Do not request them, print them, transmit them in chat, or store them in SQLite or a service. Use public poe.ninja, pobb.in, or WeGame URLs and consider official OAuth if authenticated imports are added later. The upstream MCP rejects session cookies with `POE2-COOKIE-REJECTED`.

Borrow architectural ideas only. Do not copy GPL-3.0 code, skill text, or substantial reference text into this MIT project. Check separate licenses for the PoB, PoB2, and PobTools-zh upstreams.

## P4A2 and 1.0 evidence

- No standalone public P4A2 repository was found in the snapshot. The `poe2/apps/mcp/README.md` identifies `p4a2` as the default `POB2_MCP_SERVER_NAME` for `@pob4agents/pob2-mcp`.
- P4A2 is an internal service name for a stateless, multi-tenant PoE2 MCP. The snapshot lists `poe2_import_build`, `poe2_diagnose_build`, `poe2_inspect_build`, `poe2_what_if`, `poe2_export_build`, `poe2_ground`, `poe2_craft_and_item`, `poe2_trade_and_regex`, and `poe2_get_guide`.
- The v0.1.7 changelog describes 1.0 data adaptation for the core, analyzers, solvers, and importers. v0.1.10 predated the planned 2026-12-11/12 launch in the snapshot. Treat this as pre-adaptation, not post-launch test evidence.

## Open verification items

| Item | Status |
|---|---|
| Exact Bilibili/YouTube statements about P4A2 web and the 1.0 patch preview | Not checked against the original videos |
| Differences between `poe2-pre-1.0` and main | Not reviewed commit by commit |
| Actual 1.0 compatibility | Pending post-launch verification |
