# Trade2 fixed-price search

The repository recorded this review on 2026-12-08 using the GitHub Contents API. The source was [exilemoulei/pob4agents](https://github.com/exilemoulei/pob4agents), which is licensed GPL-3.0. This review was not a live 1.0 search or purchase test.

## Fixed-price mode

The POE2 portion of `pob4agents` (`pob2`, a TypeScript monorepo) uses Trade2 fixed-price listings (`securable`). This skill follows the same product choice: report buyout offers and do not negotiate by whisper. POE1 uses a different trade API and workflow. Do not copy the POE1 search or chat flow into a Trade2 query.

This repository's script builds the payload offline. Its mode label describes the intended listing workflow. The script does not select or verify that mode on the website, submit a search, or resolve a listing ID. Open the official Trade2 page and select fixed-price listings there. The generated league URL is a search-page template, not a purchase or results link. Use the [bundled payload](../assets/trade-payload-example.json) as a shape example.

## Upstream notes

- The upstream repository has separate CLIs: POE1 `pob` uses Python and Lua, and POE2 `pob2` uses TypeScript. They correspond to the PathOfBuilding and PathOfBuilding-PoE2 upstream projects.
- Its POE2 package advertises 0.5.5+ support. The 1.0 data-model work began in v0.1.7, and v0.1.10 (2026-12-07) was a prelaunch release. That work did not establish postlaunch 1.0 compatibility.
- Reusable ideas include concise skill entries, optional references, requiring actual PoB2 output for simulation claims, and stopping when a modifier is not modeled. Use `[PoB2 not simulated]` for those claims in English and `[PoB2未模拟]` in Chinese.

## Credentials and license

Never ask the player to provide `POESESSID`. It is an account credential, and a leaked session cookie may allow account access. This skill uses public pages and offline payload generation. It does not read, store, or transmit cookies. Public character links (poe.ninja, pobb.in, or WeGame share links) can be used for related build workflows without asking for a cookie. Any future official OAuth integration is out of scope here.

The repository drew on the behavior and documentation patterns of the GPL-3.0 `pob4agents` project. This skill implements them independently without copying code or substantial text.

## Unverified at the time of review

- The bundled league name `Conquerors of Wraeclast` was provisional. Verify the league against the live Trade2 page before presenting a link. On launch, the first entry from the poe.ninja leagues endpoint was the proposed cross-check.
- The public-format payload may not match postlaunch 1.0 fields. Use current official results to confirm behavior rather than treating this example as live evidence.
- The remote P4A2 MCP service was not validated against 1.0. This skill does not depend on it.
