---
name: mare-playtest
description: "Verify a Roblox change through Studio playtests, mobile layouts, multiplayer behavior and performance measurements. Use to reproduce bugs or prepare a release report."
---

# Separate proof from expectation

Pick one claim at a time. Name the build, the place being tested, the exact action, the expected observation and a failure that would disprove it. Prefer a scratch copy or an isolated environment for tests that mutate state. Keep live data and publishing outside the test.

## Minimum useful passes

| Risk | Reproduction | Evidence |
| --- | --- | --- |
| First use | Join alone, make one mistake and retry without developer narration | Time and frame of first understood action |
| Shared state | Join after a change, act simultaneously, leave, rejoin | Compare server revision and two client views |
| Touch | Approach the object with the thumb controls present | Button bounds, TextFits and actual tap outcome |
| Input switch | Move from mouse to controller and close a modal | Focus before and after, shortcut response |
| Streaming | Leave a region, return and repeat | Binding count and current state on reappearance |
| Long session | Repeat the effect or round, including interrupted actions | Instance count, connections owned, memory trend |

Select applicable rows. Add game-specific tests such as a missed landing, a race finish tie or an inventory retry. A device simulator tests layout. Measure thermal behavior and frame time on real baseline hardware when possible.

## Performance comparison

Use the same camera path, graphics level, device and build settings. Warm up each run. Collect frame times over equivalent windows, report median and a slow percentile plus the worst reproducible spike. Separate server work, client scripts, rendering, physics and network effects using the relevant profiler. Compare a single change against the baseline. Restore any simulator and network settings changed for the test.

## Report

Use passed, failed or untested per claim. Attach only sanitized screenshots and minimal reproduction steps. Include expected and observed values with units. For a failure, identify the smallest layer that reproduces it and add a regression check there. A source scan, offline test, emulated device and real multiplayer session answer different questions.
