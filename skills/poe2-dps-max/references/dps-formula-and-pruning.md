# DPS formula and pruning

The data and model in this reference are a 0.5.5 snapshot checked on
2026-12-08 against the official CDN extracts. Refresh skill, tree, and
support values before making a 1.0 ranking.

## Contents

- [Formula](#formula)
- [Calculation order](#calculation-order)
- [Spells, attacks, and damage over time](#spells-attacks-and-damage-over-time)
- [Data sources](#data-sources)
- [Pruning workflow](#pruning-workflow)
- [Validation](#validation)
- [Community stage benchmarks](#community-stage-benchmarks)
- [References and open questions](#references-and-open-questions)

## Formula

```text
Noncritical hit = (base + added × damage effectiveness)
                × (1 + sum(increased))
                × product(1 + more)
                × conversion and gain-as-extra by damage type
                × enemy resistance, penetration, and damage taken

Average hit = noncritical hit × [1 + critical chance × (critical multiplier - 1)]

DPS = average hit × attacks or casts per second × hits per attack × hit chance
```

Increased bonuses add within a pool. Two +100% increased bonuses make a
×3.0 multiplier. Independent more bonuses multiply. Two +40% more bonuses
make ×1.96, not ×1.8. An additional increased bonus has a smaller relative
effect in a larger pool. A 45% critical chance with a 250% multiplier gives
an average factor of `1 + 0.45 × 1.5 = 1.675`.

## Calculation order

| Step | Factor | Notes |
|---|---|---|
| 0 | Base damage | Spell gem level or weapon damage |
| 1 | Added flat damage | Gear and supports |
| 2 | Damage effectiveness | The skill's multiplier on the applicable base |
| 3 | Increased/decreased | Sum modifiers within each applicable damage pool |
| 4 | More/less | Multiply each modifier independently |
| 5 | Conversion | Converts part of one type into another, removing it from the original type |
| 6 | Gain as extra | Adds damage of another type without subtracting the original |
| 7 | Critical strikes | Use critical expectation for averages |
| 8 | Enemy factors | Resistances, penetration, damage taken, and physical armour |

Conversion and gain as extra are distinct PoE2 operations. Compute each
damage type separately and check the skill's exceptions before simulating.

## Spells, attacks, and damage over time

- **Spells** use the gem's base damage plus added damage scaled by the
  effectiveness multiplier. Multiply by critical expectation and cast
  speed. Evaluate gem level before buying gear purely for flat damage.
- **Attacks** apply effectiveness to weapon base damage plus added
  damage. Use the mean of weapon damage rolls, then factor in attack rate
  and accuracy. Consider enemy evasion and distance, and check whether
  dual wielding combines weapons into one hit for the chosen skill.
- **Damage over time** starts from initial hit damage and the applicable
  base ailment fraction. Apply relevant increased and more modifiers.
  For total damage, multiply by the adjusted duration. Do not multiply
  separate critical damage into a DoT unless the effect explicitly supports
  it. Check how the initial critical hit is handled for the specific ailment.

## Data sources

| Value | Table or fields |
|---|---|
| Per-level damage, speed, cooldown, and cast time | `GrantedEffectsPerLevel.json`: `CostMultiplier`, `AttackSpeedMultiplier`, `Cooldown`, `AttackTime` |
| Damage stats, effectiveness and critical chance | `GrantedEffectStatSetsPerLevel.json`: `BaseResolvedValues`, `BaseMultiplier`, `SpellCritChance`, `AttackCritChance` |
| Localized stat text | `stat_translations` or `.csd` |
| Support more values | Support rows in `GrantedEffectsPerLevel` and `SkillGems` |
| Passive increased values | Node stats in `PassiveSkills.json` |
| Weapon ranges, speed, and critical chance | `BaseItemTypes.json` |

No raw table outputs DPS. Derive an estimate from the factors and verify
with PoB2 rather than treating extracted stats as simulated damage.

## Pruning workflow

1. Confirm unique anchors, support budget, Lineage gem rules, and target
   stage. Set the unique anchor before dividing the remaining budget.
2. Rank supports by applicable increased and more values. Drop supports
   that add little or no damage, and account for skill shape. For example,
   a strong perfect-timing charge skill can serve early progression without
   qualifying as an endgame mapping skill.
3. Examine growth across levels. A reference endgame gem band is levels
   20–30. Exclude candidates that cannot function in the target stage.
4. With five slots and 30 supports there are already 142,506 unordered
   combinations per skill. Use a staged search:
   - Compare bare skills at levels 1, 10, 20, 30, 40, 60, 80, and 90 from
     the applicable source table. Investigate a 50%+ jump or a value more
     than twice the same-category median, rather than treating it as proof.
   - Hold the weapon and generic passive allocation fixed. Try common
     high-value support sets and fully enumerate the best five skills.
   - Compare gear at fixed budgets such as 1, 5, 10, and 50 Divine. Use
     damage per Divine alongside absolute DPS.
   - For mechanics the formula cannot model, record the anomaly and
     corroborate against patch changes or public reports without giving
     bug reproduction or exploitation instructions.
5. Pass at most ten surviving combinations to PoB2. Return fewer when fewer qualify.

## Validation

Use consistent gear, buffs, and enemy configuration. Compare the
`PinnacleSustained` Combined DPS returned by the `poe2-pob-verify` workflow,
not the raw tooltip. Separate formula estimates from measured or simulated
results, and mark unsupported effects `[PoB2 not simulated]`.

Compare against a sourced boss HP estimate for the target stage. Kill time
is HP divided by sustained DPS before movement, mechanics, and immunity
phases. The community heuristic used a 2–4× penalty for actual fights.
A low estimated kill time is not proof a build can kill in one second.

## Community stage benchmarks

These are 0.5.5 community heuristics for fully buffed PoB DPS, not official
requirements.

| Stage | Area level | Effective DPS | Survival baseline |
|---|---|---|---|
| Act 1 | 1–15 | 3k–10k | Life 300+ |
| Act 2 | 16–31 | 15k–40k | Life 800+ |
| Act 3 | 33–45 | 40k–80k | Life 1,500+ |
| Act 4 | 46–53 | 80k–120k | Life 2,000+ |
| Interludes (old 0.5 structure) | 54–65 | 120k–180k | Life 2,500+ |
| T1–T5 | 65–69 | 50k–100k | EHP 2,000+ |
| T6–T10 | 70–74 | 100k–200k | EHP 2,500+ |
| T11–T14 | 75–78 | 150k–300k | EHP 3,000+ |
| T15 comfortable farm | 79 | 200k–500k | EHP 3,000+ and a defensive layer |
| Heavily modified T15 / T16 | 79–80 | 1M+ | EHP 3,500+ |
| Trial bosses | 60+ | 200k+ | Life 3,000+ or ES 6,000 |
| Mid-tier pinnacle (Xesht, Olroth, Simulacrum, Kulemak) | 79+ | 500k+ | Life 4,000+ or ES 8,000 |
| High-tier pinnacle (Arbiter of Ash, King in the Mists) | 82+ | 1M+ | Life 5,000+ or ES 10,000 |

GGG had not published official HP or DPS thresholds for these benchmarks.
The Arbiter's roughly 5M normal HP and over 22M Uber HP are a single-source
community estimate, Unverified in this snapshot.

## References and open questions

- [Spell research](https://github.com/hivemindoverlord/poe2-mcp/blob/HEAD/docs/research/POE2_SPELL_DAMAGE_RESEARCH.md)
  and [attack research](https://github.com/hivemindoverlord/poe2-mcp/blob/HEAD/docs/research/POE2_ATTACK_DAMAGE_RESEARCH.md)
- [Damage scaling order](https://poe2.stratlore.com/en/guides/damage-scaling-order-conversion-gain-as-extra/)
  and [DPS calculator](https://jscalc-blog.com/poe-2-dps-calculator/)
- [Community pinnacle boss guide](https://www.switchbladegaming.com/path-of-exile-2/endgame-boss-guide/),
  [T15 DPS guide](https://timesaver.gg/blog/poe2-t15-dps-requirement-0-5-5),
  and [Arbiter guide](https://metaroad.gg/poe2/bosses/poe2-arbiter-of-ash)

Recheck 1.0 skill values, rankings, and stage benchmarks after extracting
updated data. Actual Arbiter HP and alleged bug behavior were not verified.
