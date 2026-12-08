# poe.ninja economy API

Evidence snapshot from 2026-12-08 based on requests and the [official API documentation](https://poe.ninja/docs/api). These observations are historical, not an uptime or compatibility guarantee.

## Public economy endpoints

| Endpoint | Behavior |
|---|---|
| `GET /poe2/api/economy/leagues` | League list. The first entry represents the active league in this workflow. The observed list included `Forbidden Rites`, `Runes of Aldur`, and `Standard`. |
| `GET /poe2/api/economy/exchange/current/overview?league={league}&type={type}` | Exchange prices. `Standard` with `Currency` returned `primary=divine` in the observed response. |
| `GET /poe2/api/economy/stash/current/item/overview?league={league}&type={type}` | Stash item prices. Types include `UniqueWeapons`, `UniqueArmours`, `UniqueAccessories`, `UniqueFlasks`, `UniqueCharms`, and `UniqueJewels`. |

`Standard` with `UniqueWeapons` returned `lines: []` in the observed response. This is valid. Check the league and type rather than assuming a price exists.

## API use

- The API is unversioned and has no SLA or stability guarantee. Public support permits use, but the endpoints can still change.
- HTTP responses are cached for roughly five minutes and may include an ETag. The source notes report updates every 15 minutes for PoE1 and roughly every hour for PoE2. More frequent polling wastes requests.
- Use an identifiable application and contact in the User-Agent. For desktop or client products, use a backend with caching and rate limiting rather than calling once for every user.
- Do not replicate the entire poe.ninja site.

## Non-public endpoints

Builds, profiles, characters, Path of Building, and authentication are internal/non-economy interfaces, not supported third-party endpoints. Even if a request works, do not build on it. Access can change, excessive or abusive clients can be blocked, and using internal data can bypass players' privacy choices or strain the service.

## Not verified in the snapshot

- The 1.0 league name `Conquerors of Wraeclast`: use the first league returned at launch rather than hardcoding a name.
- 1.0 support in community MCP tools such as poe2brain, POEMCP, or poe2-mcp: check each separately after launch.
- A general PoEDB static-data API: the notes identified only the documented share endpoints `GET /pob/:id/raw` and `POST /pob/api/gen`. Do not invent a general `api.poedb.tw/search` interface. See [PoEDB Path of Building sharing](https://poedb.tw/us/PathOfBuilding).

See the [endpoint and type catalog](../assets/ninja-endpoints.json) for parameters and category names.
