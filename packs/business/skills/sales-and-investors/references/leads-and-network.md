# Leads and network

## Score prospects (0 to 100, adjust with the user)
Role fit 30, industry fit 25, recent relevant activity 20, influence 10, location 10, past engagement with the user 5. Merge duplicates across sources; flag thin records as low confidence.

## Warm paths, warmest first
Person both know; investor or adviser of the target company; shared employer or school; shared event or program; public interaction. Confirm each edge; similar bios prove nothing.

## Ranking introducers
For targets `t` with weight `w(t)`, introducer `m` at distance `d` hops (direct = 1), decay 0.5:

```python
def bridge(direct, second, w, decay=0.5, alpha=0.3, engagement=0.0, beta=0.2):
    """direct: {target: hops} from m. second: {target: hops} from m's contacts you lack."""
    score = 0.0
    for t, weight in w.items():
        first = weight * decay ** (direct[t] - 1) if t in direct else 0.0
        extra = alpha * weight * decay ** second[t] if t in second else 0.0
        score += max(first, extra)  # best path per target
    return score * (1 + beta * engagement)  # engagement in 0..1
```
`second` holds the shortest distance per target over all those contacts. Taking the best path per target is deliberate: summing every second-order path lets one account with thousands of contacts outrank real relationships. Tiers: direct and strong, ask for an intro; only indirect, conditional ask; none, direct outreach. The defaults are tunable starting values, not measured ones; show them with the result.

## Cleaning a network
Ask for priorities, platforms, a do-not-touch list and how aggressive. Negative signals: abandoned account, stale one-way follow, off-priority, repeated silence. Positive: reciprocity, recent activity, real exchanges, bridge value. Return four lists (prune, review, keep, add) with reason and confidence. Never remove followers; removing an accepted connection is manual review. Platforms restrict automation (X forbids bulk or automated following; LinkedIn's user agreement bans bots and automated activity): the user applies the changes by hand.
