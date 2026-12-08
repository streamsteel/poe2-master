---
name: poe2-filter-regex
description: Validates paste-ready Path of Exile 2 stash and vendor search regexes and checks NeverSink filter releases. Use when players ask how to install or update loot filters with FilterBlade, search a stash, or screen Waystones or gear at league start.
license: MIT
compatibility: Python 3 standard library. GitHub access is required for the release check, but regex validation works offline.
metadata:
  author: poe2-master contributors
  version: "1.0.0"
---

# NeverSink filters and search regex

## Guardrails

- Separate **Fact** (observed or sourced), **Inference** (derived from facts), and **Speculation** (unconfirmed, not part of the conclusion). Use `PENDING_GGPK` or **Unverified** for unresolved 1.0 claims. The `[PoB2 not simulated]` label does not apply to release or regex checks.
- Never request, fill in, or store `POESESSID`. Do not provide bug reproduction or exploit instructions. Reuse ideas from GPL-3.0 pob4agents only, never its code or substantial text.

## Workflow

1. Determine whether the player needs a filter, a search expression, or both. Respond in the player's language. Preserve exact localized item and modifier text in expressions intended for that client.
2. For a filter, run `python3 scripts/filter_update.py` from this skill directory. Inspect the latest GitHub release notes before claiming 1.0 support. The script only flags a possible match based on the tag or title.
3. Help the player choose one [installation method](references/filter-install.md): follow an official listing for automatic updates, export a customized FilterBlade filter, or download a local `.filter` file. Start with Regular or Semi-Strict and increase strictness if there is too much loot. Enable it under **Esc → Options → Game → Filters**. Restart the game after following a filter.
4. For a search expression, run `python3 scripts/regex_build.py` from this skill directory. The script validates the bundled [master expression](assets/master-regex.txt). Its `--parts` option describes categories but does not generate alternate expressions. Select a suitable pattern from the [regex guide](references/regex-guide.md) or generate one for the matching client language and requested modifiers.
5. Treat 250 characters as the script's working limit, not a verified 1.0 client limit. If the expression exceeds the working limit, remove optional modifiers and recheck. If the client still rejects it, verify the actual field before making a claim.

## Examples

```bash
# Validate the bundled localized regex offline.
python3 scripts/regex_build.py

# Inspect defense search notes, then read the actual patterns in the regex guide.
python3 scripts/regex_build.py --parts defense

# Check the latest GitHub release, then read its notes to confirm support.
python3 scripts/filter_update.py
python3 scripts/filter_update.py --repo NeverSinkDev/NeverSink-PoE2litefilter
```

## Output format

- For regex, return the paste-ready expression on its own line, the client language, the character count, the intended search window, and what it matches. Say whether the client limit was verified or only checked against the working limit.
- For filters, report the actual release tag, publish time and URL if available, compatibility status, and the selected installation method. Mark missing information **Unverified**. On a failed release query, report the failure and do not invent a tag or URL.
## References

- [Filter installation](references/filter-install.md) covers platform paths, installation options, release evidence, and strictness.
- [Regex guide](references/regex-guide.md) covers syntax, search fields, verified source links, and language-specific patterns.
- [Installation data](assets/filter-install.json) lists paths, methods, and the historical release status.
- [Master expression](assets/master-regex.txt) preserves the copy-ready localized pattern.
