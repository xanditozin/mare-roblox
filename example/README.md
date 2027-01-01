# Farol do Sal

[Download the Studio place](https://github.com/xanditozin/mare-roblox/releases/latest/download/FarolDoSal.rbxlx) · [Português](../README.pt-BR.md)

![The boat crossing after the four lamps are lit during a Studio playtest](../docs/img/arrival.png)

Walk along the pier. When you reach a post, press E, the gamepad X binding or the on-screen control. A lamp and its direct neighbours change together. Follow the deck marks if the character blocks your view. Wait for a hint after a pause.

<details>
<summary>First two tides · Soluções das duas primeiras marés</summary>

On the first tide, turn post 4. On the second, turn 1 and 4 in either order. An end post changes two lights. An interior post changes three.

Na primeira maré, vire a alavanca 4. Na segunda, vire a 1 e a 4 em qualquer ordem. As pontas mudam duas luzes. As alavancas do meio mudam três.

</details>

## Inside the place

[build.py](build.py) writes an editable XML place. Run `python example/build.py` from the repository root, then open `example/build/FarolDoSal.rbxlx` and press Play. Save Studio edits under another name before rebuilding. The compiler only reads the three local Luau sources. It requires no account tokens or network calls.

| File | Responsibility |
| --- | --- |
| [Puzzle.luau](src/Puzzle.luau) | Four-bit state, one mask per switch, hint search and acceptance rules |
| [Harbour.server.luau](src/Harbour.server.luau) | Prompt handling, character and distance checks, cooldowns, tide reset, light and lever state |
| [Watch.client.luau](src/Watch.client.luau) | Ticket, keyboard and touch prompts, contextual hint, local boat animation and sound |
| [test.luau](test.luau) | Independent breadth-first search, adjacency, reversibility and guard checks |

Bit zero is the leftmost lamp. Turning post 4 applies mask 12. The first state is 3, so the next state is 15. The server serializes round, move count, light mask and hint into the same attribute. It disables prompts for nine seconds on success. Progress is shared within a server and resets when it closes. The tiny level keeps streaming off. The boat animation is cosmetic and may start later for someone who joins during the crossing.

## Field test

![Interaction on the simulated iPhone in landscape](../docs/img/touch.png)

| Check | Evidence in the first release |
| --- | --- |
| All board states | Luau CLI visited 16 states and 64 transitions. Each hint reduces shortest distance by one. |
| Solo input | Studio Play accepted the E key and a simulated press of Virar 04. Each solved the opening tide. |
| Recovery | Falling below the pier returned the keeper to spawn. Two quick presses registered one turn. The next tide opened after the crossing. |
| Device layout | Desktop, iPhone 13 landscape and iPad 10th generation simulator inspected. No physical device measurements. |
| Layout regression | [HUD check](../skills/mare-hud/scripts/check_hud.luau) found zero issues for eight desktop and nine phone elements. A temporary 20 × 20 button and a shortened hint box produced three findings. |

For a multiplayer test, start a local server with two players. Trigger the same lever together and check for one move. Trigger distinct levers and check both clients converge. Join during the crossing and wait for the next tide. Verify that the ticket and four physical lamps agree. This two-client test, hardware gamepad input, audio quality under load and real-device performance remain unverified.

**Em português** · Abra o arquivo local e clique em Jogar. O tabuleiro é compartilhado no servidor. O jogo usa peças nativas e sons internos do Roblox, sem dados persistentes, plugins ou uploads. Para alterar as regras, edite Puzzle.luau e rode novamente os testes e o gerador. O guia acima separa os testes realizados daqueles que ainda precisam de dois jogadores ou de hardware físico.
