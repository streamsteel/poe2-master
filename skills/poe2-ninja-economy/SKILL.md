---
name: poe2-ninja-economy
description: Looks up Path of Exile 2 exchange rates and unique item prices with the public poe.ninja economy API and stores local SQLite snapshots. Use for Divine Orb or Exalted Orb prices, league price checks, price comparisons, or league-start baselines.
license: MIT
compatibility: Python 3 standard library with SQLite and network access to poe.ninja public economy endpoints.
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# Query poe.ninja economy prices

## Guardrails

- Distinguish **Fact** (actually returned values), **Inference** (a trend derived from snapshots), and **Speculation** (an unsupported forecast). Mark absent or 1.0-pending values **Unverified** or `PENDING_GGPK` as appropriate. Do not backfill 1.0 with 0.5 or 0.5.5 prices. Use `[PoB2 not simulated]` only when discussing mechanics a PoB2 run did not model, with the localized equivalent for Chinese reporting.
- Use only public economy endpoints. Never call internal builds, profiles, or other non-economy APIs, bypass privacy settings, or request `POESESSID`. Flag unexplained price anomalies rather than instructing players to exploit bugs. Use GPL-3.0 pob4agents for ideas only, without copying code or substantial text.

## Workflow

1. Read the [API guide](references/ninja-economy-api.md) for the public endpoint policy and the [endpoint catalog](assets/ninja-endpoints.json) for supported categories.
2. Run `python3 scripts/ninja_sync.py` from this skill directory for the default `Currency` query. Unless the player explicitly specifies a league, the script uses the first league returned by the leagues endpoint. Do not hardcode older league names.
3. The script always queries exchange overview. Use an exchange category with `--type` and check `lines`. For unique item prices, use the public stash item overview documented in the [API guide](references/ninja-economy-api.md), not `ninja_sync.py`. An empty array is valid and does not imply a zero price. Verify the league and type before drawing a conclusion.
4. Use the five-minute local cache. Sync roughly once per hour for PoE2 rather than polling faster than the data refreshes. The script writes the response into local SQLite. It prints a fetch summary, not a per-item price table.
5. For an individual exchange price, read the matching record from the `exchange_lines` SQLite table. For a unique item, read the matching entry from the public stash overview response. Report the league, type, time, and denomination. Respond in the player's language and preserve exact localized item names where needed for matching.

## Examples

```bash
# List supported types without a network request.
python3 scripts/ninja_sync.py --list-types

# Save the active league's currency rates for a Divine Orb price lookup.
python3 scripts/ninja_sync.py --type Currency --db ninja-economy.sqlite

# Check a named league's exchange rates, allowing for an empty response.
python3 scripts/ninja_sync.py --league Standard --type Currency
```

## Output format

- The script reports `ok`, `league`, `type`, `lines`, `cached`, `db`, and `fetched_at` on success. Failure reports `ok: false` and `error`, with exit code 2 for a fetch failure or 3 for a write failure.
## References

- [API guide](references/ninja-economy-api.md) describes permitted access, cache behavior, and observed empty responses.
- [Endpoint catalog](assets/ninja-endpoints.json) lists the endpoints, request parameters, and supported types.
- [Official API documentation](https://poe.ninja/docs/api) is the source for access and use rules.
