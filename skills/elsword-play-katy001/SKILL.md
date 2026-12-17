---
name: elsword-play-katy001
description: Play character Katy001 (Elsword) in town and dungeons using verified SendInput controls and screenshot checks.
version: 0.0.1
---

# Play Katy001 (Elsword)

Play **Katy001** (Elsword, Gaia server, Lv 5+, target class: **Knight Emperor** / Path 1) in **Ruben Village** and early dungeons using screen observation and hardware-compatible keyboard/mouse input.

## Verified Input Rules

- **Do not use 0ms taps or scan-code-only (`wVk=0`) calls** — `x2_dx11.exe` ignores them for gameplay.
- Always focus the Elsword window (`SetForegroundWindow`) and send `SendInput` with **both `wVk` and `wScan`** plus a real hold duration (`0.07s+` for actions, `0.5s–1.5s` for movement).
- Use [tutorial_keys.py](file:///D:/ai-elsword/scripts/tutorial_keys.py) (`hold`, `dash`, `jump_move`, `combo`) for keyboard actions, and `computer_use.click` for UI buttons.

## Keybindings (Katy001 — Elsword)

| Action | Key | Notes |
|---|---|---|
| Move / Jump / Drop | `left`, `right`, `up`, `down` | Hold `0.3s–1.5s` to walk; tap `up` to jump |
| Dash | `left`×2 or `right`×2 (hold 2nd) | Fast horizontal traversal |
| Basic Attacks | `z` (light), `x` (heavy) | Default combos: `z,z,z,x` or `z,z,x` |
| Active Skills | `a`, `s`, `c` | Unlocked on Katy001's bottom hotbar (`A`, `S`, `C`) |
| Awakening | `ctrl` | Use when Awakening Gauge is ready (e.g., boss room) |
| Quick Slots (Potions) | `1`–`6` | Use when HP/MP drops below safe threshold |
| Dialogue / Cutscene | `return` / `escape` | Advance NPC dialogue (`return`) or skip (`escape`) |

## Gameplay Loop

1. **Observe state:** Capture the Elsword window with `get_window_state(include_accessibility_tree=false, include_screenshot=true)` and identify the current screen:
   - **Town (Ruben Village):** Top-right shows `เริ่มต้นเจียน` (Start Dungeon) and town minimap.
   - **Dungeon / Combat:** Top-left shows HP/MP (`Lv 5 Katy001`), bottom-right shows room minimap with red dots (monsters) or orange icon (boss).
   - **Dialogue / Cutscene:** Dark overlay with `Enter` button or `ESC = ทางออก`.
   - **Unknown / Popup:** Stop immediately if an unrecognized screen appears 3 times in a row.
2. **Enter dungeon from town:**
   - Click `เริ่มต้นเจียน` (top-right button in town) or follow the active quest NPC/dungeon selection UI, then confirm entry.
3. **Clear each room:**
   - Move/dash toward red dots on the minimap (`dash right` / `jump_move right` for upper platforms).
   - Engage monsters with `combo z,z,z,x` and weave skills `a`, `s`, `c` when off cooldown.
   - When **"ไป! >"** appears with a glowing blue portal, move/jump into the portal to advance to the next room.
4. **Boss room:**
   - Press `ctrl` to Awaken if available, then burst with `a`, `s`, `c` and `z,z,z,x` combos until the boss is defeated.
5. **Post-dungeon / Town return:**
   - Advance result/reward screens with `return` or UI clicks, verify HP/MP and inventory, and stop cleanly if any unexpected prompt appears.

## Safety Limits

- **Vision + Input only:** Never read/write game memory or inject DLLs.
- **No cash-shop / real-money actions:** Never spend cash items or buy anything without explicit user approval.
- **Fail-safe stop:** Halt after 3 consecutive unknown screens and report the screenshot to the user.

## Verify

- Before and after each room/transition, capture a fresh screenshot with `get_window_state` and confirm:
  - Character position moved on the minimap or background.
  - HP/MP and skill cooldowns updated as expected.
  - No stuck state or unrecognized modal blocking input.
