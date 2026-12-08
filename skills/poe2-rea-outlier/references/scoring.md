# Outlier scorecard and report template

These thresholds define the project's 2026-12-08 screening rubric, not scores measured for 1.0 candidates. See the [machine-readable scorecard](../assets/rea-scoring.json).

## Scorecard

Score each dimension from 0 to 2 for a maximum of 10.

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Numerical deviation | Less than 15% from the median | 15–50% from the median | More than 50% from the median or an apparent data-entry error |
| Mechanical novelty | Small change to an existing mechanic | New but explainable mechanic | No known precedent |
| Verification cost | Requires endgame gear | Testable with league-start gear | Testable with normal gear or a low budget |
| Time to monetize | Requires endgame | Can be monetized during league start | Can be monetized on opening day |
| Hotfix risk | Likely immediate fix | May be fixed later | Intended mechanic where only tuning appears likely |

A score of 7 or more qualifies for Top 20 consideration after PoB2 verification. Scores of 5–6 go on the watchlist. Discard scores below 5.

## Report template

```markdown
## POE2 balance outliers — patch and date

| # | Type | Name | Signal and source | Deviation | PoB2 status | Launch evidence | Score | Decision |
|---|---|---|---|---|---|---|---|---|
| 1 | Skill | 瓦斯之箭 | Explosion damage increased in the patch notes | Unverified | [PoB2 not simulated] | Pending | Not scored | Watch |

- Fact — cite the patch, original data row, or observed result.
- Inference — explain the reasoning; mark unmeasured upside Unverified.
- Speculation — mark Unverified, explain what would verify it, and exclude it from decisions.
```

Use `[PoB2未模拟]` for the same status in Chinese responses.

## Verification criteria

- **Passed** — poe.ninja price increase exceeds 50% and recorded gameplay confirms the candidate. Follow up.
- **Failed** — the price signal is absent, testing disproves the candidate, or a hotfix invalidates it. Discard.
- **Unverified** — no useful price or gameplay data after 48 hours. Move it from the Top 20 to the watchlist.
