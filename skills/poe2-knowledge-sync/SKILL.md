---
name: poe2-knowledge-sync
description: Checks public Path of Exile 2 guide, creator, and economy sources and records deduplicated links in local SQLite. Use for source reachability checks, daily knowledge refreshes, guide updates, or public market and creator monitoring.
license: MIT
compatibility: Python 3 standard library with SQLite and network access to the public source list.
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# Sync public knowledge sources

## Guardrails

Separate **Fact**, **Inference**, and **Speculation**, mark claims without supporting evidence **Unverified**, and keep them out of verified conclusions. Use `PENDING_GGPK` for unresolved 1.0 game-data claims. The `[PoB2 not simulated]` label does not apply to reachability or source freshness.

Sync only public material. Never ask for, transmit, or store `POESESSID`, private information, or account credentials. Do not document game exploit reproduction. GPL-3.0 pob4agents is an ideas-only reference, not a code or text source.

## Workflow

1. Read the [source inventory](assets/sync-sources.json) and [source notes](references/sources.md). Check sources at the documented cadence instead of treating a single reachability result as evidence that a guide is current.
2. From this skill directory, run `python3 scripts/sync_sources.py --check-only` for a read-only reachability check. The script uses HEAD and can retry with GET. It checks the listed URLs, not individual guide or video contents.
3. Review new public links separately. For streamers, check titles, VOD clips, and recurring chat terms rather than complete livestreams. Cross-check community guides against in-game evidence, poe.ninja, poe2db.tw, or PoB, as applicable. Do not merge advice from different authors or versions.
4. Use `--add` to record reviewed or pending public URLs. The script deduplicates by `source + url` and writes to local SQLite only. Use `--db` to select a database, or use the default `knowledge.db` in the skill directory. New rows have a blank title and an unverified version placeholder. Track the source, author, version, and verification status in the review before relying on the item.
5. Check the JSON report and review every entry in `failed`. Reachability does not establish freshness, correctness, or 1.0 compatibility. Recheck 0.5 and 0.5.5 advice against 1.0 before promoting it to a finding.

## Examples

```bash
# Check every listed source without writing the database.
python3 scripts/sync_sources.py --check-only

# Record two example public URLs in a local database.
python3 scripts/sync_sources.py --db knowledge.db \
  --add https://devilcatpoe.com/ https://poe.ninja/poe2/economy
```

## Output format

The script reports `checked_at`, `db`, `sources`, `added`, `skipped_duplicate`, and `failed`. Each source includes its name, URL, status, HTTP code when available, and any error. A nonempty `failed` list results in exit code 2. It does not mean no URLs were written when running without `--check-only`.

Summarize the run in the player's language. Retain exact source titles and handles when useful.

## References

- [Source notes](references/sources.md) explain what each source can support and how to cross-check it.
- [Source inventory](assets/sync-sources.json) lists the exact URLs and preferred refresh cadence.
