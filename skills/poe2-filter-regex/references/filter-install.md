# Install a NeverSink filter

Source notes from the PoE2 1.0 league-start research, section 4 (checked 2026-12-08). The source notes confirm the links and paths below, but 1.0 compatibility is unverified. Check the latest release with `scripts/filter_update.py` and read its notes before relying on it.

## Sources

| Entry | Link | Notes |
|---|---|---|
| Main repository | [NeverSink-Filter-for-PoE2](https://github.com/NeverSinkDev/NeverSink-Filter-for-PoE2) | Filter project and installation README |
| Latest Lite release | [NeverSink-PoE2litefilter releases](https://github.com/NeverSinkDev/NeverSink-PoE2litefilter/releases/latest) | Download link from the project README |
| Customization | [FilterBlade](https://filterblade.xyz) | Preview, edit, and export. Sync Auto is a paid feature. |
| Follow a filter | [Official PoE filter listings](https://www.pathofexile.com/account/view-profile/NeverSink-3349/item-filters) | Automatically updated but not editable and does not support styles. |

## Installation options

1. **Follow an official listing.** Follow a strictness level from the player profile, restart the game, and select the filter in **Esc → Options → Game → Filters**. Followed filters update automatically.
2. **Export from FilterBlade.** Select Path of Exile 2, choose **Login with PoE**, select a build in **Auto-Adjust** and set strictness. Choose **Export filter to PoE** or download the resulting `.filter` file.
3. **Install a local file.** Download a `.filter` file from GitHub Releases and place it in the root of the game's documents directory, not a subfolder or `onlinefilters`. Enable it under **Esc → Options → Game → Filters**. Download a fresh copy at least once per league, since local files do not update automatically.

| Platform | Game documents directory |
|---|---|
| Windows | `Documents/My Games/Path of Exile 2` |
| Windows with Documents moved to OneDrive | `OneDrive/Documents/My Games/Path of Exile 2` |
| Steam Deck or Linux (Steam compatibility prefix) | `steamapps/compatdata/2694490/pfx/drive_c/users/steamuser/My Documents/My Games/Path of Exile 2` |
| PS5 or Xbox | Use an official Follow listing or FilterBlade Sync. FilterBlade does not offer console downloads. |

The [machine-readable installation data](../assets/filter-install.json) lists the same options and paths.

## Strictness and updates

- The source lists seven strictness levels from Soft to Very Strict. Start with Regular or Semi-Strict for the campaign. Increase strictness when too much loot is shown.
- The project README describes updates about 4–6 hours before league start, then every few weeks, with another economy-driven update 7–14 days after launch.
- **1.0 status is unverified.** A 2026-12-01 guide had no GGG filter details or NeverSink announcement for 1.0. Recheck GitHub Releases before launch.

## Other filters

- Filter of the Wandering Path is a community option that hides more items.
- Greengroove's Filter targets fast mapping.
- The built-in Lite filter is a basic option that requires no download.
