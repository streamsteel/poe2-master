# PoB2 verification guide

This evidence snapshot was recorded on 2026-12-08 using pob2 0.1.10, engine 0.23.1, game patch 0.5.5, and tree version `0_5`. The recorded 0.5.5 checks do not establish 1.0 compatibility. See the [PoB2 upstream releases](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/releases) and [pob4agents background](pob4agents-ideas.md) for context.

## Local pob2 CLI

The default wrapper path is `~/workspace/poe2-agent/tools/pob2/bin/pob2`. Set `POB2_CLI` to override it. The standalone CLI was tested independently of the wrapper in the 0.5.5 snapshot.

| Command | Use |
|---|---|
| `pob2 load <source>` | Import a code, XML, `@file`, stdin, or a supported public pobb.in, PoE2DB, poe.ninja, or WeGame link. |
| `pob2 summary` | Read headline DPS, EHP, life, Spirit, resistances, and versions. |
| `pob2 diagnose [source]` | Run load, summary, and deeper audit and see explanatory notes. |
| `pob2 audit` | Inspect damage adjustments, unsupported modifiers, quest rewards, lineage conflicts, mana exhaustion, and Vaal limb data. |
| `pob2 skills`, `pob2 tree`, `pob2 config`, `pob2 items` | Inspect skill groups, passives, configuration, and equipment separately. |
| `pob2 what-if` | Compare changes to equipment, passives, or gems before applying changes. |

The wrapper takes a file or stdin rather than a URL. For a public pobb.in link, save the raw export at `https://pobb.in/pob/<code>` to a file before passing it to the wrapper. The CLI can also load it with `pob2 load @file`. For CLI automation, use `pob2 --json --offline` to get JSON and skip network updates.

## Red-text gate

Review `diagnose` or `audit` before recommending gear or trade. A nonzero `coreCount` means an unsupported modifier may affect the core DPS/EHP calculation. Identify the likely direction of impact before continuing. Report moderately relevant effects such as `符文經脈`, `石拳之道`, charms, and flasks if omitted from the panel. Omit low-relevance effects such as experience bonuses and the Marksman modifier from the DPS conclusion.

A historical Martial Artist comparison held six builds constant except for the main skill. PoB2 omitted three core effects: two instances of `武術專精` (spending Combo reduces ES recharge delay by 0.2 seconds, and gaining Combo grants one additional Combo) and `武術大師` (all attack hits grant Combo). The panel may be low. Another 22 moderately relevant effects were not modeled. All six main skills hit the mana exhaustion threshold at +1 gem level (maximum sustainable delta +0), so mana recovery needs attention before raising the gem level.

## Unsupported mechanics

Use only actual PoB2 output for DPS, EHP, resistances, and crafting probabilities. Do not estimate unmodeled values or borrow PoE1 mechanics. If a mechanic remains unmodeled after two checks, report the known facts and mark it `[PoB2 not simulated]` or `[PoB2未模拟]` in Chinese-facing reports.

A clean red-text gate is not proof of a full simulation. Mark conditional bonuses as **Unverified** if the output does not confirm how they were counted. If sustained charge generation is unverified in the audit, explain that charge gaps can lower critical chance and damage in actual boss fights.

## Panel DPS versus sustained DPS

Use `PinnacleSustained` for the conclusion. Keep raw panel Combined, sustained CombinedDPS, and Raw distinct. The sustained view excludes unsupported uptime assumptions such as all three charge types active and all enemy conditions active. For solo pinnacle fights without adds, Headhunter cannot acquire new buffs and Cannibalism cannot restore life on kill.

Recorded example: level 100 Twister Mercenary, Gemling Legionnaire (`古靈軍團`), patch 0.5.5.

| Measure | Recorded value |
|---|---:|
| Panel Combined (305,215 hit DPS + 843 ignite DPS) | 306,058 |
| PinnacleSustained | 231,730 |
| Raw (also excludes charm and Utopia inflation) | 216,186 |
| Sustained / panel | 0.757 |
| Raw / panel | 0.706 |

- The build ranked first by level on poe.ninja, not by DPS.
- A 75% critical chance and 8.3 critical multiplier imply an expected multiplier of `1 + 0.75 × 7.3 = 6.475`. In the historical record, `AverageDamage 177,049 × Speed 1.6576` was reported as 293,476, against TotalDPS 305,215. Treat the reported +11,739 (+3.85%) gap and its cause as unverified. Secondary skills or Herald of Ice explosions were hypotheses, not findings.
- Survival and resources: 1,651 life, 0 armour, 0% block, 22% chaos resistance, 44,920 expected EHP (dependent on evasion and deflection), 17.1 seconds to mana exhaustion, and a 39 Spirit shortfall.
- The record reports that recalculated defence was around 20–40% lower than stats embedded in the saved build. The cause is unknown. Prefer the conservative PoB2 recalculation.

## Controlled main-skill comparison

Keep equipment, passives, and configuration fixed. Change only `mainSocketGroup` or replace the main gem with a candidate and compatible supports. For each build, run `pob2 load @file`, `pob2 summary`, and `pob2 diagnose`.

The 2026-12-08 comparison found that `CombinedDPS` tracked the main skill rather than summing all skills in the tested build. Disabling `閃現打擊` reduced Combined from 869,595 to 28,547 (−96.7%). Disabling `霹靂閃` did not change it. The target was a level 82 boss (Arbiter of Ash, `灰燼仲裁者`) with 50% elemental resistances, not a regular monster.

## Credential and installation boundaries

- Import public poe.ninja, pobb.in, or WeGame links. Never request, print, or accept `POESESSID` in chat or a service. Any credential use stays entirely under the player's control on their own machine. Prefer official OAuth if authenticated imports are ever added.
- For export codes longer than 4,096 characters, use a file or public link. If checking an existing local authentication state, only use `pob status`, not the credential itself.
- Do not ask users to pipe unreviewed installation scripts directly into a shell.

## Version transfer

The pre-launch 1.0 notes listed Shadow (Assassin and Infiltrator) and Duelist (Knight and Master-at-Arms). The workflow does not assume a class or ascendancy. Read them from the submitted build and check that the local CLI supports its game patch.

## Open verification items

| Item | Status |
|---|---|
| Cause of the reported +3.85% TotalDPS gap | Unverified |
| Why embedded and recalculated defence differ | Unverified |
| Individual more multipliers for Salvo, Projectile Acceleration III, and lineage gems | Unverified |
| Full inclusion of conditional Gemling modifiers such as `整合效率` and `进阶奇術` | Unverified |
| Actual charge uptime in pinnacle fights | Unverified |
| Arbiter of Ash life for the target patch | Unverified. The historical notes attributed an estimate of roughly 5 million life to Switchblade alone. Do not use it as verified health or claim a real kill time from it. |
| Actual 1.0 CLI compatibility | Pending a post-release test |
