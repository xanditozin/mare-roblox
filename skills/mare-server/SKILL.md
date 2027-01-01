---
name: mare-server
description: "Implement or review Roblox multiplayer state, server-owned rules, client inputs, lifecycle and replication in Luau. Use for shared interactions, remotes or desync."
---

# Document the state transition before wiring events

Find the current entry points and reuse their conventions. Write one row per action with actor, current phase, allowed target, transition, visible result and retry behavior. Keep private logic and grants in server containers. Clients own presentation. Use one pure transition function where practical, with engine-dependent checks at the boundary.

## One shared interaction

1. Resolve the actor from the engine callback. Derive the target and cost from server data. Check permission, current character and health, finite numeric ranges, location where relevant, phase and rate. A prompt's appearance is a convenience, never proof of eligibility.
2. If two players can contend for the same object, define the policy. Per-player cooldown protects one input stream. A per-object guard handles two people pulling the same lever. Distinct levers can still act independently.
3. Keep check and in-memory commit together without yielding. For operations that must yield, reserve the action, recheck the round or revision after the yield, and release the reservation on all outcomes. Tie persistent grants to a durable operation identifier.
4. Replicate a coherent snapshot for a newcomer. Independent field changes can arrive at different times. For small boards one attribute can encode a whole revision. For larger state use versioned snapshots and deltas with a resync path. Keep private fields out of public attributes.
5. Subscribe and reconcile existing players and characters idempotently. Disconnect stale bindings on respawn, departure and instance removal. Avoid deriving global state from a streamed client's visible part count.

## Evidence

Exercise a valid change, a duplicate request, simultaneous actors, invalid phase, missing character, stale completion callback and a mid-round join. Check that rejected actions have no side effects. Record which tests ran in pure Luau and which ran with two real clients. Do not infer network correctness from a local function test.
