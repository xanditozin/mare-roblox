# Contributing to Maré

English and Portuguese reports are welcome. A useful first contribution is a small project that exposes one wrong assumption. Try a hinge pivot, a compact Android screen, or a late join during the boat crossing. Include what you expected, what happened and how to reproduce it. Please check for an existing issue before opening another.

## Before proposing a change

1. Keep each skill useful when copied by itself. Use a unique `mare-*` name, a narrow description and relative links. Add an example where the skill should apply and a nearby case where it should stay out of the way.
2. For a bug, add a failing example first. Prefer tiny generated buffers and pure Luau state tests over storing entire projects. For visual work, attach comparable captures with viewport sizes. Distinguish a simulator from real hardware.
3. Use content you have permission to share. Remove account identifiers, private place names, tokens and chat. Never attach a whole private game as a reproduction.
4. For reusable code include its license and provenance. Send only changes that can be distributed under the project's [MIT license](LICENSE).

## Local checks

From the root with Python 3.10+ and the [Luau CLI](https://github.com/luau-lang/luau/releases) on PATH, run

```sh
python -m unittest discover -s tests -v
python example/build.py
luau-analyze example/src/Puzzle.luau example/test.luau
luau example/test.luau
```

Studio engine types are absent from the standalone analyzer. For runtime changes also follow the [Studio checklist](example/README.md). Report skipped checks. The generated place is a release artifact. Edit the Python builder or Luau files and rebuild.

If you find an issue involving secrets, remove sensitive details and use a private reporting channel when available. Do not post credentials or live player data.
