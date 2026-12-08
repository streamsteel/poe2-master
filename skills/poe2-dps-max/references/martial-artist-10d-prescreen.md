# Martial Artist: historical 10 Divine prescreen

The 0.5.5.10 snapshot was checked on 2026-12-08 using the RePoE and official
CDN extracts. Flicker Strike, Falling Thunder, and Glacial Cascade
`damage_multiplier` values were cross-checked with `BaseMultiplier`.
This is an endgame (level 90+, T15 or Arbiter of Ash) Martial Artist
example, not a live 1.0 ranking. The observed high-end PoB2 damage is
not the damage of a 10 Divine loadout.

## Contents

- [Example constraints](#example-constraints)
- [Raw damage multipliers](#raw-damage-multipliers)
- [Prescreen order](#prescreen-order)
- [Budget](#budget)
- [Same-base PoB2 comparison](#same-base-pob2-comparison)
- [Unmodeled effects](#unmodeled-effects)
- [Open questions](#open-questions)

## Example constraints

1. No Mageblood.
2. Up to 10 Divine for equipment plus up to 10 Divine extra for premium
   supports. The maximum of the example is 20 Divine.
3. No added Lineage gems except the explicitly allowed anchor 艾利絲鐘琴.
4. Target the Arbiter of Ash (level 82 normal, 84 Uber). The referenced
   0.5.5 guide reported fire resistance and cold vulnerability. An
   older wiki table lists three 75% resistances, so don't mix the versions.
5. Permitted anchors are Polcirkeln, 艾利絲鐘琴, 莫里奧·英維克圖斯, and 巧思.
   These exact localized names are retained for item and gem lookup.

Confirm the player's real budget, unique anchors, support costs, Lineage
rules, and target stage before applying the example.

## Raw damage multipliers

All damage multipliers are percentages. `—` means the value was not
recorded. Newer 0.5 skills with no ActiveSkills granted effect entry,
such as Whirling Assault, used the corresponding RePoE skill row.

| Skill | L20 | L26 | L30 | L30/L20 | Attack speed | Notes |
|---|---:|---:|---:|---:|---:|---|
| Flicker Strike | 327 | 511 | 688 | 2.10 | −50% | Two additional teleports per Power Charge; +285% more attack speed during teleport |
| Falling Thunder | 437 | 585 | 711 | 1.63 | −40% | Three projectiles per charge, +50% more per charge, and another +100% more when charges are consumed |
| Glacial Cascade | 125 wave / 374 final spike | 167 / 502 | 203 / 610 | 1.62 | −25% | Eight bursts and a final spike; +425% more when consuming Freeze on a unique |
| Whirling Assault | 163 | 255 | 344 | 2.11 | −15% | Multihit rotation and Herald chain engine |
| Tempest Flurry | 140 / 421 finisher | 188 / — | 229 / 686 | 1.64 | +40% | Three-hit sequence with a strong finisher |
| Ice Strike | 187 / 405 third hit | 251 / — | 305 / 660 | 1.63 | +40% | Three hits; cold damage and Polcirkeln shatters |
| Killing Palm | 281 | 376 | 457 | 1.63 | −25% | Culling and charge tool, not the main damage skill |
| Gathering Storm | 435 / 1,014 perfect | 640 / — | 828 / 1,933 | 1.90 | 0% | High perfect-timing damage; charge shape excluded for endgame |
| Boneshatter | 312 / 724 shockwave | 418 / — | 508 / 1,381 | 1.63 | −40% | Strong shockwave requires armour break or stun setup |
| Oil Barrage | 281 | 376 | 457 | 1.63 | +200% | Channeled 360° clear, weak Arbiter single target |

## Prescreen order

1. **Glacial Cascade**, anchored by Polcirkeln. Chilled enemies can
   shatter as if Frozen, but the final spike's +425% more bonus requires
   Freeze on a unique. The example targets 80–100% cold conversion.
   Eight bursts and a final spike work for clear and bosses. Historical
   ring cost was below 1 Divine. Prioritize +2 melee gloves and a
   high-physical quarterstaff with the remaining funds.
   Sample supports: 元素軍械 II, 重擊, 近戰 II, 集中區域, 盲點.
2. **Flicker Strike**, anchored by 艾利絲鐘琴 and Polcirkeln. The
   first can grant Power Charges on Combo consumption. The second
   supports a Herald chain. The gem multiplier grew from 511% at L26 to
   688% at L30, with +285% more attack speed during teleport.
   Sample supports: 近戰 II, 盲點, 連打帶跑, 範圍集中, 永續充能,
   plus 登峰造極 II if the separate support budget permits.
3. **Falling Thunder**, anchored by 艾利絲鐘琴 for charge generation.
   Its charge-consuming burst has a cone hit and projectile payoff.
   Use it for boss burst and clear. Sample supports: 新星投射物 I,
   登峰造極 II, 盲點, 彈射 II, 戰爭鐵拳 II.
4. **Whirling Assault**, anchored by Polcirkeln, Heralds, and a stun rune.
   Fast multihits build Combo and clear; combine it with Flicker Strike
   or Falling Thunder rather than claiming its solo boss DPS represents
   the complete setup. Sample supports: 登峰造極 II, 盲點,
   範圍擴大 II, 狂怒 III, 先祖召喚 II.
5. **Ice Strike + Shattering Palm**, anchored by Polcirkeln. Shattering Palm
   supplies utility and shattering. Cold damage is relevant to the
   target's reported vulnerability. Sample supports: 元素軍械 II,
   近戰 II, 先祖召喚 II, 狂怒 III.
6. **Tempest Flurry**, considered for a Hollow Palm or comparable unarmed
   route. Its three-hit rhythm helps clearing; otherwise rank it lower.
7. **Boneshatter** for its shockwave. Check mace requirements and the
   armour-break/heavy-stun setup before considering it on a staff or
   Hollow Palm base. Treat it as a candidate, not the main recommendation.
8. **Gathering Storm**, a control for campaign and early maps. The perfect
   charge shape is not used for endgame main damage verification.
9. **Oil Barrage**, a clearing option with slow and exposure. Standing
   still to channel and low single-target damage make it a poor main skill
   for the target.
10. **Tempest Bell**, a finisher to combine with Whirling Assault or
    Flicker Strike, not a standalone build. The slam was 408% at L20
    and 860% at L30.

## Budget

The following 0.5.5 late-league prices were volatile. Do not use them
for 1.0 Day 1. Keep self-crafted gear separate from market purchases.

- Purchased anchors were estimated at 3–5 Divine: Polcirkeln below 1;
  艾利絲鐘琴 about 2–3; 莫里奧·英維克圖斯 1–4 for a basic roll and
  above 500 for a high roll to avoid; 巧思 roughly 1.
- The main damage lever was a high physical quarterstaff with flat
  elemental damage, attack speed, and melee levels. Buy for the estimated
  3–4 Divine only if a suitable self-craft is not available.
- If bought, +2 melee gloves, resistance, and Spirit items were around
  2–3 Divine. Reserve the separate 10 Divine support budget for the
  main skill rather than dividing it equally.

## Same-base PoB2 comparison

Date: 2026-12-08. The archived run used the same level 97 character, gear,
passives, and configuration, changing only the main skill group and
Mageblood presence. The enemy was set to level 82 and 50% elemental
resistances. The export `PuQHb4ueECoS.txt` was a local artifact, not bundled.
The run used `pob2 load @filename`, `summary`, and `diagnose`.

| Skill | With Mageblood | Without Mageblood | Raw tooltip with Mageblood | Estimated normal Arbiter without Mageblood |
|---|---:|---:|---:|---|
| Flicker Strike | 869,595 | 594,541 | 3,083,201 (3.55×) | About 8.4 s |
| Ice Strike | 275,954 | 192,343 | 1,067,647 (3.87×) | About 26 s |
| Tempest Flurry | 171,647 | 119,272 | 662,431 (3.86×) | About 42 s |
| Falling Thunder | 121,522 | 84,532 | 459,211 (3.78×) | About 59 s |
| Glacial Cascade | 92,913 | 64,926 | 375,935 (4.05×) | About 77 s |
| Whirling Assault | 46,217 | 32,167 | 136,961 (2.96×) | About 155 s |

Both Mageblood columns are `PinnacleSustained` Combined DPS. The last
column divides an Unverified single-source 5M HP estimate by DPS. It
excludes movement and invulnerability, so actual time may be 2–4× higher.
None of the six results suggests a roughly one-second kill.

Removing Mageblood lowered DPS by 30.1–30.5% and critical chance by
12.6 percentage points. EHP fell from 40,668 to 32,745 (−19.5%). With
Mageblood the base had 1,420 life, 3,386 ES, 75% elemental resistances,
66% evasion, and 58% deflection. This comparison rank-orders damage,
not survival. The community high-tier heuristic used 5,000+ life or 10,000 ES.

The same-base order does not replace the prescreen order. Flicker Strike
was closest to 1M sustained DPS, and Ice Strike ranked second once its
405% third hit was counted. Boneshatter requires a one- or two-handed
mace and could not run on the Sinister Quarterstaff base. Gathering
Storm, Oil Barrage, and Tempest Bell were not tested as standalone main
skills, as planned.

## Unmodeled effects

- Glacial Cascade: `[PoB2 not simulated]` for the +425% final spike
  against a Frozen unique. The condition was unmet, so do not multiply it in.
- Falling Thunder: `[PoB2 not simulated]` for the full charge-based
  projectile effect. The cone hit is present; potential understatement
  does not justify multiplying in a guessed value.
- Whirling Assault's role is clearing and building Combo, not the isolated
  single-target skill value.
- All six used identical settings for unsupported Martial Arts nodes
  (武術專精 and 武術大師), including the −0.2 s to ES recharge delay
  on Combo use and Combo generation. Twenty-two other moderate-impact
  effects were not in the displayed numbers. A +1 gem level produced
  mana exhaustion in all six setups.

The common base used a fractured high-physical quarterstaff, +1 melee
Fists of Stone gloves, Megalomaniac, Controlled Metamorphosis, and a
Time-Lost Sapphire. Removing Mageblood did not reduce it to a 10 Divine
setup. Do not quote 594,541 or 192,343 as 10 Divine damage.

## Open questions

- 1.0 skill stats, rankings, and new-league prices require a fresh pass.
- Peak boss Freeze uptime and Falling Thunder's full projectile payoff
  were not verified.
- Boneshatter needs separate verification on an eligible base.
- A real 10 Divine DPS measurement needs a separate gear set and run.

See the [formula and community benchmarks](dps-formula-and-pruning.md) and the
[Arbiter snapshot source](https://metaroad.gg/poe2/bosses/poe2-arbiter-of-ash).
