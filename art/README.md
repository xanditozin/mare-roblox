# Deck lamp · Lanterna do cais

![Close and distant geometry under the same camera](../docs/img/mesh.png)

A swept handle leaves a readable opening against the sky. The lower ring sits at Y = 0 in the exported GLBs. Broad paint bands wrap a single shared 128 × 64 palette texture. The islands intentionally share colors, so create a new unwrap before baking unique dirt or ambient occlusion.

| Export | Triangles | Local XYZ in studs | Use |
| --- | ---: | --- | --- |
| [DeckLamp.glb](DeckLamp.glb) | 4,308 | 1.65839 × 3 × 1.44714 | Hero prop |
| [DeckLampLow.glb](DeckLampLow.glb) | 2,280 | 1.66439 × 3 × 1.41502 | Background placements |

The second version spends 2,028 fewer triangles. Compare the top rim and the arch. Reducing radial segments changes the silhouette and slightly changes the width and depth. Check collision clearances independently. These are two alternative assets. Studio does not switch between these files automatically.

## Rebuild

From the repository root with Blender on PATH, use a fresh background instance. Tested with Blender 5.3.1. These commands write to `art/` and replace matching generated files. Keep hand edits in separate files.

```sh
blender --background --factory-startup --python-exit-code 1 --python art/lantern.py -- --save-source
blender --background --factory-startup --python-exit-code 1 --python art/lantern.py -- --low --save-source
```

Add `--render-lamp` after the final separator to render a transparent study. For a different color, edit the eight swatches in [lantern.py](lantern.py). Adjust the lathed profiles to change the shell or the arch function to change grip clearance. The script rescales final height to 0.84 m. Each export contains a single static mesh with one material and several closed overlapping components.

## Review

```sh
python skills/mare-mesh/scripts/inspect_glb.py art/DeckLamp.glb --height 3 --grounded --limit 5000
python skills/mare-mesh/scripts/inspect_glb.py art/DeckLampLow.glb --height 3 --grounded --limit 2500
```

Both files passed Khronos glTF Validator with zero errors and warnings at release. These checks cover the exported files. In Studio, preview one model at a time using **Meter** and **Scale Factor 1**. Compare its height to a three-stud Part. Inspect bottom pivot, material, collision, near and distant silhouettes before using it in production. The [playable place](../example/README.md) uses separate native Parts and has no mesh upload dependency.

**Em português** · O primeiro comando do Blender gera a versão detalhada e o segundo gera a leve. Com `--save-source` você também obtém arquivos .blend editáveis. No Studio, use metro e fator 1, compare com uma peça de 3 studs e confira o pivô na base. Os GLBs não foram enviados à plataforma.
