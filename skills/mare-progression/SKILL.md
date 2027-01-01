---
name: mare-progression
description: "Design Roblox progression, reward pacing, inventory or save rules for simulators, tycoons, RPGs and persistent worlds. Use for balance and data integrity."
---

# Model a session before tuning prices

Inspect the current units, saved schema, server grant path and the next decision the player can buy. Distinguish permanent unlocks, session-only counters, consumables and purely visual rewards. For a short round with no durable value, leave progress in memory.

## Economy worksheet

For one representative goal record starting balance, price, reward per success, attempt duration, success rate, travel time and unavoidable spending. Compute expected net gain per cycle. If it is zero or negative, flag the blocked route. Otherwise estimate cycles as the ceiling of the remaining cost divided by expected net gain. State assumptions. Variance and time lost on failures can make a single estimate misleading.

Example for a workshop upgrade costing 72 parts with 12 in hand. A 40-second run earns 10 parts on success, succeeds 80% of the time and consumes two parts every run. At six expected net parts per run, allow roughly ten runs or 6 minutes 40 seconds. Check a slow route and a losing streak. A player with no parts still needs a viable first attempt. Compare what the next upgrade changes in the decision, beyond the payout number.

## Durable changes

- Keep balances, inventory checks, grant rules and prices server-side. With persistence, distinguish unavailable data from a new account. A failed load must never initialize and overwrite a returning player's record.
- Define schema version, migration, session ownership, save schedule and conflict policy. Keep UpdateAsync transforms free of external effects. They may be retried. Bound retries and observe service budgets.
- For duplicate deliveries, record an operation ID alongside the grant in the same durable update when possible. For multi-record trades, design recovery for a partial commit before enabling the exchange. Avoid assumptions of cross-key atomicity.

Use isolated data or test doubles. Compare fresh, returning and migrated records. Simulate a stalled save, duplicate delivery, server shutdown and reconnect. Return a balance table with assumptions, the first meaningful unlock and an explicit list of failure cases still open.
