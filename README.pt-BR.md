![Maré, ferramentas para criadores de jogos no Roblox](docs/img/mare.png)

[English](README.md) · [Abrir o exemplo no Studio](https://github.com/xanditozin/mare-roblox/releases/latest/download/FarolDoSal.rbxlx) · [Guia por gênero](docs/genres.md) · [Como contribuir](CONTRIBUTING.md)

# Maré

Dez skills para quem cria jogos no Roblox com Blender e Luau. Há dois verificadores que funcionam sem assinatura de IA. Um lê a malha exportada e o outro examina a interface durante a partida. Você pode instalar só as skills de que precisar.

## Comece pelo Farol do Sal

[Baixe o arquivo do jogo](https://github.com/xanditozin/mare-roblox/releases/latest/download/FarolDoSal.rbxlx), abra no Roblox Studio e clique em **Jogar**. Aproxime-se de um lampião e use **E**, **X** no controle ou o botão **Virar**. A alavanca muda a própria luz e as que estão ao lado. Acenda as quatro para trazer o barco de volta.

![Partida no simulador de celular com o botão Virar 04](docs/img/touch.png)

As marcas no cais identificam cada alavanca. No bilhete, o sinal de mais mostra as luzes acesas. Se você travar, espere pela dica. A próxima maré traz outra configuração. [Código e testes da partida](example/README.md).

## Confira uma malha

Na raiz do repositório, com Python 3.10 ou superior, execute

```sh
python skills/mare-mesh/scripts/inspect_glb.py art/DeckLamp.glb --height 3 --grounded --limit 5000
```

O comando mede a altura em studs, verifica se a base local está em zero e conta triângulos por malha. Troque o limite por 4000. O modelo de perto ultrapassa o orçamento em 308 triângulos. Repita com `art/DeckLampLow.glb` para comparar.

![A lanterna detalhada usa 4.308 triângulos e a leve usa 2.280](docs/img/mesh.png)

[Reconstruir no Blender](art/README.md) · [Limites do verificador](skills/mare-mesh/references/measure.md) · [Verificador de interface](skills/mare-hud/scripts/check_hud.luau)

## Instalação

Substitua `../MeuJogo` pelo caminho de uma pasta de projeto existente. Se usar o iniciador do Python no Windows, pode trocar `python` por `py -3`.

```sh
git clone https://github.com/xanditozin/mare-roblox.git
cd mare-roblox
python install.py --project "../MeuJogo" --agent both --dry-run
python install.py --project "../MeuJogo" --agent both mare-mesh mare-art-review
```

A primeira chamada mostra os destinos. A segunda instala duas skills. Para instalar as dez, omita os nomes. Use `--agent codex`, `--agent claude` ou `--agent both`. O instalador recusa pastas de skills já existentes e preserva o conteúdo local. Se preferir, copie cada pasta completa para `.agents/skills/` no Codex ou `.claude/skills/` no Claude Code. Remova só as pastas que instalou para desinstalar.

As instruções das skills estão em inglês. Você pode pedir o trabalho em português.

| Etapa | Exemplo de pedido |
| --- | --- |
| [Conceito](skills/mare-brief/SKILL.md) | $mare-brief Qual decisão vale testar na primeira sala da minha dungeon? |
| [Modelagem](skills/mare-mesh/SKILL.md) | $mare-mesh Confira se o banco cabe no corredor e se o pivô fica no chão. |
| [Personagem](skills/mare-character/SKILL.md) | $mare-character Diferencie estas criaturas pela postura e pelo modo de andar. |
| [Mapa](skills/mare-world/SKILL.md) | $mare-world A primeira curva esconde a saída da pista? |
| [Interface](skills/mare-hud/SKILL.md) | $mare-hud Teste o inventário em português com o celular na horizontal. |
| [Controles](skills/mare-feel/SKILL.md) | $mare-feel Compare o instante do pouso com o som e a poeira. |
| [Servidor](skills/mare-server/SKILL.md) | $mare-server Dois jogadores podem receber a última peça ao mesmo tempo? |
| [Progressão](skills/mare-progression/SKILL.md) | $mare-progression Calcule o tempo da primeira compra para quem erra metade das tentativas. |
| [Direção de arte](skills/mare-art-review/SKILL.md) | $mare-art-review O que deixa estes NPCs genéricos quando oculto os nomes? |
| [Testes](skills/mare-playtest/SKILL.md) | $mare-playtest Separe o que testamos no Studio do que precisa de dois clientes. |

No Claude Code, troque o prefixo `$` por `/`. Consulte o [guia com dez gêneros](docs/genres.md) e as [referências técnicas](docs/field-notes.md).

## Recrie o jogo

```sh
python example/build.py
python -m unittest discover -s tests -v
luau example/test.luau
```

Abra `example/build/FarolDoSal.rbxlx`. A última linha usa a [CLI do Luau](https://github.com/luau-lang/luau/releases) e roda as regras sem o Studio.

[Licença MIT](LICENSE) · Projeto independente de [xanditozin](https://github.com/xanditozin).
