---
name: mare-hud
description: "Design or fix responsive Roblox HUDs, menus and interactions for touch, keyboard and gamepad. Use when layout, localization, safe areas or focus affect play."
---

# A useful HUD in a moving world

Write down the next action, the consequence and what must stay visible during it. Watch the game once with the HUD hidden. Choose a visual reference from this world for the information that is genuinely missing. A ferry ticket can carry the current tide. A repair invoice can list missing parts. Keep familiar control glyphs intact.

## Layout

1. Inspect the live hierarchy and the script that owns it. Use one client owner. Separate decorative full-bleed art from safe interactive content. Start interactive ScreenGuis inside CoreUISafeInsets and account for chat, thumb controls and platform prompts.
2. Lay out the longest real label first. Let text grow or wrap and constrain the parent. Cap wide panels. Use a scrolling region for overflow. Inspect actual TextFits and absolute bounds after rendering. Tiny scaled text can technically fit and still be unreadable.
3. On a short wide display, compare moving the objective sideways to shrinking it. Test with the avatar beside the target. If the character hides the action, anchor a context-sensitive button in clear screen space. Reserve a touch area near 48 logical pixels as a starting point and check it on device.
4. Communicate each state twice when useful. An unavailable item can show a lock shape and the missing requirement. Do not encode success only in red and green. Support reduced motion with an immediate final state.

For a reproducible snapshot, open [check_hud.luau](scripts/check_hud.luau), set SCREEN_NAME to the target ScreenGui and run the code in Studio's client Command Bar during Play. Let layout settle and open the target state first. The script reads visible descendants and prints paths, never text content. It flags small active controls, TextFits failures and likely clipping. It ignores screen overflow inside scrolling frames. Rotation, overlap, disabled controls and touch reach need visual review. Check each finding before editing.

## Input and state

Use Activated for ordinary buttons and restore the last meaningful controller focus after closing overlays. Handle input changes while the menu stays open. For a custom ProximityPrompt, ensure only the visible prompt receives the touch, release held inputs and clear stale references when it hides. Retain keyboard and controller bindings. Let the server authorize the action.

Test open, cancel, retry, respawn and rapid reopen. Compare small landscape, tablet, desktop and any supported portrait or console views. Use the longest translation and an empty state. Return a frame pair with viewport dimensions, clipped text or conflicts found, and the controls actually exercised.
