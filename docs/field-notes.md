# Field notes · Blender to Roblox Studio

Checked on 1 January 2027. These are production choices for this kit. Measure your own camera, player rig and target devices before adopting its numbers.

## What changed in the tools

Roblox's [Cube announcement](https://about.roblox.com/newsroom/2026/02/accelerating-creation-powered-roblox-cube-foundation-model) describes generating functional parts such as wheels. It gives artists a useful question to ask of any generated prop. Where does motion actually happen? For a hand-built or generated lamp, separate the mounting point from the visual shell. Verify that the lever rotates around its pin and that two players agree on the light state. Keep generated geometry as a starting point until it passes the same reviews as hand-authored work.

The [June 2026 importer update](https://devforum.roblox.com/t/more-control-over-importer-custom-scale-factor-and-updated-unit-conversions/4644371) changed conversion for metre-based files. Record unit and factor with the export instead of baking an old conversion into the mesh. One reproducible check uses 0.84 m × 25 / 7 = 3 studs. Compare that height against a reference in Studio. Keep the foot at the origin when the asset is intended to sit on a floor.

## Two budgets

The [general geometry specification](https://create.roblox.com/docs/art/modeling/specifications) lists 20,000 triangles per mesh, with separate requirements for avatar items. The project budget depends on how often the object appears, visible screen area and target hardware. Both deck lamps meet the general ceiling. Only the lighter one meets a 2,500 triangle budget.

Changing the number of radial segments removed about 47% of the triangles. That does not predict a 47% frame-time improvement. Follow Roblox's [performance guidance](https://create.roblox.com/docs/performance-optimization/design) by reusing imported assets and comparing the same run on baseline hardware. Inspect material splits, texture memory and overdraw alongside triangle counts.

## What made the demo less generic

- **A physical reference.** A [ship signal lantern](https://www.1stdibs.com/furniture/lighting/lanterns/polished-steel-ships-signal-lantern/id-f_31656412/) suggests a ribbed optical drum, protective bars and a carrying bail. The game emphasizes the lever instead. One object is meant to be carried and the other stays bolted to a pier.
- **A place.** The bands of [Itapuã's lighthouse](https://lcfaco.blogspot.com/2015/11/farol-de-itapua-bahia.html) informed the skyline. The bay, pier, keeper and puzzle form a fictional location. The repeated paint bands connect the lamps to the tower.
- **A rule the player can see.** A ferry ticket carries the tide number and four punched marks. Deck stripes identify each post. When a character stands in front of a lens, the lever and ticket preserve the state. On a short, wide screen the ticket moves aside to reveal the tower.
- **A constraint.** Native Parts let a new user open the sample without uploading a mesh or configuring asset permissions. The detailed Blender prop is a separate import exercise.

## Code and provenance

The server checks interaction range, phase, health and cooldown. See Roblox's [client-server boundary guidance](https://create.roblox.com/docs/scripting/security/client-server-boundary) and [ProximityPrompt reference](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt). A puzzle guard is only one layer for games with persistent value.

The original scripts, skill text, generated geometry and documentation are distributed under [MIT](../LICENSE). The workflow draws on community practices in [Roblox Skills](https://github.com/EL4CTEO/roblox-skills), [Roblox AI Skills](https://github.com/SyphoDev-yt/roblox-ai-skills) and the [Agent Skills specification](https://agentskills.io/specification). No third-party skill packs, reference photos, font files or sound files are bundled. The example references built-in Roblox resources by name. Rights to those resources and third-party marks remain with their owners. Screenshots document Studio playtests. Blender renders illustrate the separately exported prop.

## Resumo em português

Na modelagem, comece pela função da peça. O lampião portátil precisa de espaço para a mão. A versão do cais precisa mostrar a posição da alavanca. O modelo leve perde cerca de 47% dos triângulos ao reduzir os segmentos dos anéis. A diferença de desempenho depende da cena e do aparelho. Compare o enquadramento real, confira o tamanho com uma peça de referência e valide no Studio antes de aprovar a importação.
