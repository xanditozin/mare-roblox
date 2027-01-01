![Maré. A brass and vermilion deck lamp. Skills for Roblox developers.](docs/img/mare.png)

[Português do Brasil](README.pt-BR.md) · [Play in Studio](https://github.com/xanditozin/mare-roblox/releases/latest/download/FarolDoSal.rbxlx) · [Genre guide](docs/genres.md) · [Contribute](CONTRIBUTING.md)

# Maré

Ten project skills for Roblox developers who work in Blender and Luau. Use them with Codex or Claude Code, or run the mesh and HUD checks yourself. The example game opens in Roblox Studio without plugins, asset uploads or an AI subscription.

## Try the example

Download [Farol do Sal](https://github.com/xanditozin/mare-roblox/releases/latest/download/FarolDoSal.rbxlx), open it in Studio and press **Play**. Walk up to a lamp. Each lever flips its own light and the ones beside it. Light all four to guide the boat home. The next tide starts with a different puzzle.

![Four harbour lamps, a keeper and a striped lighthouse in Roblox Studio](docs/img/pier.png)

The deck marks count from left to right. The ticket at the top shows which lamps are on even when the character blocks one. [See the Luau rules and test results](example/README.md).

## Check a prop in one command

From the repository root with Python 3.10 or later, run

```sh
python skills/mare-mesh/scripts/inspect_glb.py art/DeckLamp.glb --height 3 --grounded --limit 5000
```

The inspector reads the actual vertex and index buffers. Try a 4,000 triangle limit, then swap in `art/DeckLampLow.glb`. The first fails the budget and the second passes. Both stand three studs tall.

![Blender renders of the close and distant models, 4,308 versus 2,280 triangles](docs/img/mesh.png)

[Rebuild in Blender](art/README.md) · [Measurement limits](skills/mare-mesh/references/measure.md) · [Check a live HUD](skills/mare-hud/scripts/check_hud.luau)

## Install what you need

Clone this repository next to an existing game folder. Replace `../MyGame` with its path. The installer uses the Python standard library. It only copies files into that project and refuses existing skill folders.

```sh
git clone https://github.com/xanditozin/mare-roblox.git
cd mare-roblox
python install.py --project "../MyGame" --agent both --dry-run
python install.py --project "../MyGame" --agent both mare-mesh mare-art-review
```

Choose `codex`, `claude` or `both`. Omit the skill names for the full kit. For a manual install, copy entire skill folders into [`.agents/skills/`](https://developers.openai.com/codex/skills/) or [`.claude/skills/`](https://code.claude.com/docs/en/skills). To uninstall, remove only the Maré folders you installed. Review local changes before replacing an older copy.

In Codex, try **$mare-mesh Check the dock lamp against a 3-stud height and a 4,000 triangle budget.** In Claude Code, try **/mare-art-review Compare these two spawn screenshots. Which landmark gets hidden by the phone HUD?**

| Skill | Use it to answer |
| --- | --- |
| [mare-brief](skills/mare-brief/SKILL.md) | What choice can we test in a single room? |
| [mare-mesh](skills/mare-mesh/SKILL.md) | Is this prop the right size and inside the triangle budget? |
| [mare-character](skills/mare-character/SKILL.md) | Do these companions still look different without color? |
| [mare-world](skills/mare-world/SKILL.md) | Can a player see where to go from spawn? |
| [mare-hud](skills/mare-hud/SKILL.md) | Which labels clip or become hard to tap? |
| [mare-feel](skills/mare-feel/SKILL.md) | Why does this action feel late or weightless? |
| [mare-server](skills/mare-server/SKILL.md) | Who owns this transition when two players act at once? |
| [mare-progression](skills/mare-progression/SKILL.md) | Can a slow player afford the first upgrade and recover from a loss? |
| [mare-art-review](skills/mare-art-review/SKILL.md) | Which generic detail can become a useful clue? |
| [mare-playtest](skills/mare-playtest/SKILL.md) | What did the test actually prove? |

## Build and verify

```sh
python example/build.py
python -m unittest discover -s tests -v
luau example/test.luau
```

The last command uses the [standalone Luau CLI](https://github.com/luau-lang/luau/releases). The Python suite works without it. [Field notes and sources](docs/field-notes.md) explain the art decisions and the limits of these checks.

[MIT](LICENSE) · Independent community project by [xanditozin](https://github.com/xanditozin). Roblox, Blender, OpenAI and Anthropic do not sponsor this project.
