---
name: poe2-trade-helper
description: Builds fixed-price Path of Exile 2 Trade2 search payloads. Use when a player wants to find a buyout listing, price-check a unique or rare item, compare comparable listings, or fill a gear slot.
license: MIT
compatibility: Python 3.11+ for the bundled script. Live listing verification requires the official Trade2 website.
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# POE2 Trade Helper

Generate a search payload offline. Use Trade2's fixed-price (`securable`) listings only. The script does not submit a search, retrieve listings, or buy anything.

## Guardrails

- Do not contact sellers, negotiate by whisper, place orders, exploit trade bugs, or handle account credentials. Never ask for `POESESSID`.
- Do not present 0.5 or 0.5.5 data as 1.0 facts. The bundled league name is a prelaunch placeholder. Confirm the league before using it.
- Do not copy code or substantial text from the GPL-3.0 project `pob4agents`. Its fixed-price approach inspired this skill.
- Mark unsupported DPS claims `[PoB2 not simulated]` (`[PoB2未模拟]` in Chinese replies). Do not invent missing prices, stats, or DPS.

## Workflow

1. Confirm the league, the item name as it appears in the player's Trade2 locale, the price range in Divine Orbs, and whether to limit results to online sellers. For the Chinese listing example, use the Traditional Chinese item name exactly as written.
2. Read the [Trade2 fixed-price reference](references/trade2-securable.md) for the mode and verification limits. Run [`scripts/trade_search.py`](scripts/trade_search.py) to generate the payload.
3. Give the player the official league search page and the relevant filters. The generated URL is a page template, not a result link. Only call a link a listing or result link when the site has provided that link. The player opens the site and completes any purchase.
4. Compare only fixed-price offers from the same league, time window, and comparable item requirements. Use the low end of comparable offers as a working range rather than the highest listing or a single outlier.
5. If listings have expired, are unavailable, or have not been checked, report that explicitly and do not supply a substitute price.

## Examples

Run from this skill directory. These commands make no network requests.

```bash
# Search for native Trade2 text and produce the league page template.
python3 scripts/trade_search.py --name '神聖石' --min-price 0.9 --max-price 1.1 --online --print-url

# Generate an unrestricted price query for a localized item type.
python3 scripts/trade_search.py --name '傳奇匕首' --type '匕首'
```

Check that the first payload has `query.status.option` set to `online` and both bounds under `query.trade_filters.filters.price`. If the minimum exceeds the maximum, the script exits with status 1. A valid payload is not evidence of a live offer.

## Output format

- Report the league, item and filters, search-page URL, and whether live listings were seen. The script returns `ok`, `league`, and `payload` among its JSON fields. It includes `trade2_url` only with `--print-url`.
- Separate **Fact**, **Inference**, and **Speculation**. A timestamped observed asking price is a fact about the listing, not a completed sale. A possible price drop is an inference with its reasoning. A rumored spike is speculation and must not justify stockpiling.
- Label missing evidence **Unverified**. Reply in the player's language and preserve localized item and modifier text.

## References

- [Trade2 fixed-price behavior, credentials, and licensing](references/trade2-securable.md)
- [Example payload for a localized fixed-price search](assets/trade-payload-example.json)
- [Official Trade2 search](https://www.pathofexile.com/trade2/search/poe2/)
