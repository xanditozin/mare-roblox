---
name: mare-world
description: "Lay out or revise Roblox maps, modular environment kits, sightlines and navigation for a specific camera, including mobile and streaming constraints."
---

# Make the route visible

Trace spawn to the first meaningful interaction, then trace a return or recovery route. Record camera height, zoom limits, avatar width, travel speed and the device with the narrowest useful view. In a racing game use stopping distance. In a top-down game use visible tiles and target overlap.

## Three checks on the greybox

- **Frame.** Capture the initial view with the real HUD and character. Mark the action, the landmark and the likely obstruction. Orbit a quarter turn and repeat. If two objectives overlap, move one in depth or laterally before adding markers.
- **Path.** Walk the route on the slowest supported controller. Measure the narrowest gap, steepest slope, jump landing window or longest blind approach. Test failure recovery and the reverse route. Gate collisions on simple shapes and leave ornamental pieces out of the path.
- **Edge.** Enter at a streaming boundary and as a late joiner. Stream out and back. Check that local effects reconnect without duplicating, and that the authoritative state survives missing geometry. For a tiny fixed scene, document any reliance on streaming being off.

## Dress the route

Use one repeated construction rule to tie the kit together, such as a pier pile with a rope band. Vary wear by use. Bleached tops face sun, tide lines share a height and paint chips at contact points. Reserve contrast for interactive edges. Mark a shortcut with its shape so it survives reduced effects or a grayscale view.

For a modular kit, place at least a corner, a mirrored approach and a run of adjacent units. Check seams, normals, repeated texture rhythm and navigation collisions. Reuse mesh and texture IDs. Compare instance and draw counts on the same route before and after a change.

Return a route sketch with measured dependencies and a short list of observed blockers. Pair every screenshot with its camera and device. If Studio is unavailable, give the capture plan and label untested distances as estimates.
