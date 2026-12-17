---
name: elsword-realtime-dungeon
description: Use when Katy001/Elsword must clear a dungeon in realtime. Elevated input server + 5 Hz look-decide-press loop.
version: 0.1.0
---

# Elsword realtime dungeon play

Per-dungeon notes (entry, layout, what went wrong): `elsword-dungeon-ruben-tree-of-el`, `elsword-dungeon-ruben-white-mist-swamp`,
`elsword-dungeon-elder-dark-forest`, `elsword-dungeon-elder-wally-castle`. For dungeons with enemies on the left or up on ledges, use `brain/hunt.py` instead of `play`.

Verified 2026-12-17: Katy001 (Lv 5) cleared **Ruben - Tree of El** in 2:42 with rank **S**.
Quest `Protect the El` and `[Growth] Growing Adventurer's Equip...` both went from 0/1 to 1/1. EXP went from 28.1% to 49.4%.

## Why an input server
- The game (`x2_dx11.exe`) runs as administrator. Windows drops keyboard and mouse input from a normal process
  (`SetCursorPos` returns error 5, and clicks do nothing). A normal agent shell is not elevated.
- Fix: start `brain/input_server.py` once as administrator (one UAC prompt). Other tools queue commands to it
  through `brain/run/cmd.jsonl` and read results from `brain/run/ack.jsonl`. Screenshots do not need admin.

## Files
| File | Role |
|---|---|
| `brain/els.py` | find the game window, screenshot (`shot`), `click(x,y)` in client pixels, F12 check |
| `brain/input_server.py` | elevated server: `click`, `hold`, `combo`, `dash`, `jump`, `play`, `quit` |
| `brain/send.py` | send one command and wait for its ack |
| `brain/realtime_play.py` | realtime dungeon loop (`play(max_sec)`) |
| `scripts/tutorial_keys.py` | SendInput with wVk+wScan and a real hold time (keys 1-4 added) |

## Steps
1. Start the server (from a bash shell):
   `powershell -Command "Start-Process python.exe -ArgumentList 'D:\ai-elsword\brain\input_server.py' -WorkingDirectory 'D:\ai-elsword\brain' -Verb RunAs -WindowStyle Minimized"`.
   Wait for `{"status":"ready","admin":true}` in `brain/run/ack.jsonl`.
2. Screenshot with `py -3.13 brain/els.py shot <png>` and check the screen before every click.
3. Enter the dungeon from Ruben Village. Coordinates are for the 1835x1032 client:
   - If the guide hand points at the quest tracker, click the quest (1664,278). This opens the Quest window. Close it with the X that the hand points at (Quest window X at 923,169).
   - Click `เริ่มดันเจี้ยน` (1580,170). The dungeon map opens.
   - Click the dungeon icon (Tree of El at 1078,420), then click `ขอเข้าดันเจี้ยน (F8)` (1656,812).
   - Wait about 8 s for the dungeon to load.
4. Run the loop: `py -3.13 brain/send.py '{"op":"play","max_sec":150}' 200`.
5. When the result screen appears (rank, ED, EXP, `ทำซ้ำอีกครั้ง (F8)` / `ออก (ESC)`), let the auto-exit timer return to town.
6. Verify in town: the quest tracker shows 1/1, plus the EXP and level values.
7. Stop the server: `py -3.13 brain/send.py '{"op":"quit"}'`. Do not leave the elevated process running.

## Loop logic (realtime_play.py)
- About 5 frames per second, at 1/3 size. HP comes from the slanted red bar in the top-left HUD
  (columns x 165-490, y ≈ 54-(x-200)*0.08). A full bar reads 1.0.
- Default action: dash right, then `z,z,z,x`. Skills `a`/`s`/`c` run on timers of 7/9/5 s.
- HP below 40%: press `1` (potion), at most once every 15 s.
- The screen is frozen for 2 s or more: jump in the move direction (stuck at a wall). Frozen for 6 s or more: press `return` (dialogue).
- Stop when F12 is pressed, when max_sec runs out, or after about 3 s of black screen (unknown screen).
- A frame is saved every 2 s to `brain/run/frames/` (gitignored). Review it as a contact sheet.

## Pitfalls
- In town, a dim overlay with a guide hand means tutorial mode. Only the highlighted control works, so click what the hand points at.
- After a clear, a popup can ask `ใช้งาน Title เดี๋ยวนี้หรือไม่?` (use a title now?). It is not part of the dungeon flow, so ask the user before you confirm it. For Title work, see `skills/elsword-title/SKILL.md`.
- The loop does not detect the result screen yet. It ends on max_sec. 150 s was enough for Tree of El.
- Never confirm purchases, cash items or unknown dialogs.

## Next improvements
- Detect the result screen and the `ไป!` portal arrow, and stop the loop early.
- Tune the skill cooldowns from the real cooldown icons on the hotbar.
