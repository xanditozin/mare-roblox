# One choice per genre · Uma decisão por gênero

[English](../README.md) · [Português](../README.pt-BR.md)

Start with a decision the player can make. The names below map to [skill folders](../skills). Use a row to scope an experiment, then change the test to fit your camera and audience. The shared lamp board is one example of a rule. Other genres need different rules.

| Genre | Small playable experiment | Failure worth testing | Skills |
| --- | --- | --- | --- |
| Obby | A visible long jump or a safer path under the bridge | A phone player cannot see the landing during takeoff | world, feel |
| Racing | Brake early for an inside line or take a wide exit | Two cars finish in one server tick and swap places on retry | server, playtest |
| Tycoon | Expand a belt or clear a bottleneck | An early purchase leaves no way to earn the next part | progression, hud |
| Simulator | Bank a small haul or travel to a better patch | Doubling yield makes every tool after the first one irrelevant | progression, brief |
| RPG | Follow tracks or ask the harbour crew | A returning player gets the same key item twice | character, server |
| Tower defense | Cover the bend or guard a second lane | A placed tower hides the lane from the placement camera | world, mesh |
| Horror | Carry a bright lamp or keep a free hand | Muting sound removes the only warning of danger | feel, art-review |
| Social roleplay | Repair the ferry together or board as a passenger | The repair needs a second player even in an empty server | brief, hud |
| Arena | Spend a dodge to enter or keep it for a counter | A late result shows two incompatible impact cues | feel, server |
| Survival | Use a plank for shelter or save it for the raft | Losing a tool on death strands the whole team | progression, playtest |

## Exemplo em português

Em um jogo de defesa, o jogador precisa enxergar a curva onde os inimigos se agrupam. Uma torre alta pode esconder a curva no celular. Faça uma versão curta com o mesmo alcance, mantenha a câmera fixa e compare a quantidade de pista visível nas duas capturas. Se a versão baixa ainda bloqueia o caminho, experimente uma base estreita ou ajuste a câmera de construção.

| Gênero | Decisão do jogador | Como testar |
| --- | --- | --- |
| Obby | Atalho ou plataforma segura | Veja se o destino aparece antes do salto no celular. |
| Corrida | Frear cedo ou abrir a curva | Simule chegada simultânea e confira o desempate. |
| Tycoon | Ampliar ou desobstruir a esteira | Faça a pior compra inicial e tente recuperar o saldo. |
| Simulador | Voltar para vender ou explorar outra área | Cronometre a próxima compra após dobrar o ganho. |
| RPG | Seguir pistas ou conversar no porto | Retorne à missão depois de receber a chave e confira o inventário. |
| Defesa de torres | Cobrir a curva ou a segunda pista | Compare duas silhuetas na câmera de construção. |
| Terror | Levar luz ou manter a mão livre | Verifique se o perigo continua legível com o som desligado. |
| Roleplay | Consertar a balsa ou embarcar | Entre sozinho e descubra se existe uma ação útil. |
| Arena | Usar a esquiva para avançar ou recuar | Sob atraso, confira se um golpe aparece duas vezes. |
| Sobrevivência | Gastar a tábua ou guardar para a jangada | Perca a ferramenta e tente sair da ilha. |

## Transfer the rule

For a co-op repair game, change the board from four toggles to four sockets. A socket accepts a matching part once. Keep server-owned state, the coherent join snapshot and the visible change at each socket. Replace the XOR operation, solver and tests. A duplicate repair must leave the socket and inventory unchanged. A puzzle switch is deliberately reversible. A repair that consumes an item has a different contract.
