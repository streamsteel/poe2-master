# Search regex reference

Source notes from the PoE2 1.0 league-start research, section 3 (checked 2026-12-08). The tool links and search mechanics were checked. The exact 1.0 character limit remains unverified and sources disagree. The bundled [master expression](../assets/master-regex.txt) preserves the historical localized league-start pattern.

## Generators

| Tool | Coverage |
|---|---|
| [PoE 2 Regex Generator](https://poe2regex.app/) | Vendor, tablet, Waystone, jewel, and relic modifiers from PoEDB. Save profiles and share codes. Jewels include Ruby, Emerald, Sapphire, Diamond, and Time-Lost variants and minimum rolls. |
| [PoE 2 Ref Regex Builder](https://poe2ref.com/regex) | Waystone, item, and tablet search patterns using short unique fragments. |
| [veiset/poe2.re repository](https://github.com/veiset/poe2.re) | Creates and tests mapping and item-search expressions. Use alongside the two generators above. The hosted URL mentioned in the BoostMatch guide was not verified. |

Choose the right client language. Do not translate a working match fragment. For jewels and gems, generate a pattern for the relevant modifiers rather than using a hardcoded pattern.

## Search behavior

- Use Ctrl+F in a stash or vendor window or the passive tree or Atlas tree search field. Patterns match line by line and are case-insensitive.
- `|` means OR. Put a negated `!` term in its own search block. Spaces separate independent search blocks.
- The poe2regex.app FAQ and Vulkk guide cite 250 characters. PoE 2 Ref cites 50 and mentions that GGG discussed raising it to 250. The script uses 250 as a working limit, not confirmation of the 1.0 client behavior.

## English client examples

| Goal | Pattern | Source and interpretation |
|---|---|---|
| General defensive items | `"m Li\|m En\|resi"` | BoostMatch. Maximum life, maximum energy shield, or resistance. |
| Crossbow leveling gear | `"sbo\|ent sp\|to att"`, plus `"!quiver"` | BoostMatch. Crossbows, movement speed, or added attack damage. Searching for `bow` also highlights bows. |
| Useful Waystone modifiers | `"([3-9].\|1..)%.*rar\|quan\|([3-9].)%.*ed.pa"` | BoostMatch and Zanza (gamesror Steam guide). At least 30% rarity, quantity, or at least 30% pack size. |
| Waystone modifiers to avoid | `"!ele ref\|!no regen\|!less recov"` | BoostMatch. Screens for elemental reflection, no regeneration, and reduced recovery. |
| Waystones with 500%+ drop chance | `"ance.*([5-9]..)%"` | Zanza (gamesror Steam guide). Finds matching 500–999% values. |

## Localized master expression

The first non-comment line of [master-regex.txt](../assets/master-regex.txt) is the original copy-ready expression. Run `python3 scripts/regex_build.py` from the skill directory to verify its length. Do not substitute English terms in that expression.

The repository inventory snapshot (2026-12-08) recorded veiset/poe2.re as TypeScript with 55 stars and no detected license file. Check the upstream repository for current details. 1.0 compatibility was not verified. This skill links to the tool and does not copy its code.
