---
name: elsword-training-tutorial
description: Complete the first-time Elsword training tutorial (Ruben Forest) after character creation and enter Ruben Village at Lv 5.
version: 0.0.1
---

# Elsword First-Time Training Tutorial

Automates the mandatory first-time training stage in **Ruben Forest** for a newly created character until arriving in **Ruben Village** (Lv 5).

## Key Technical Findings (Input)

- **Why standard taps fail:** `x2_dx11.exe` ignores 0ms key taps and `SendInput` calls that use `wVk=0` with `KEYEVENTF_SCANCODE` alone.
- **Working input method:** Focus the Elsword window (`SetForegroundWindow`) and send `SendInput` with **both `wVk` and `wScan`** (plus `KEYEVENTF_EXTENDEDKEY` for arrow keys) and a **real hold duration** (`0.06s–1.5s`).
- **Helper script:** Use [tutorial_keys.py](file:///D:/ai-elsword/scripts/tutorial_keys.py) (`hold`, `dash`, `jump_move`, `combo`).

## Prerequisites

- Elsword (`x2_dx11.exe`) is running and OpenBot has matching privileges (run as administrator if the game runs as administrator).
- Character is at the opening tutorial cutscene (`การฝึกดาบอีกหนึ่งวัน!`).

## Steps

1. **Opening dialogue:** Click the `Enter` button in the dialogue box (or send `return`) to enter **Ruben Forest**.
2. **Walk right:** Hold `right` for ~1.5s (`python D:\ai-elsword\scripts\tutorial_keys.py hold right 1.5`) until the Dash prompt appears.
3. **Dash right:** Double-tap and hold `right` (`python D:\ai-elsword\scripts\tutorial_keys.py dash right 1.5`) until reaching the leaf platforms.
4. **Climb leaf platforms:** Jump right 2–3 times (`python D:\ai-elsword\scripts\tutorial_keys.py jump_move right 0.9`) until triggering the Bandit cutscene.
5. **Bandit cutscene:** Advance dialogue with `return` (`combo return,return,return 0.8`).
6. **Cliff & barricade:** Jump right onto the cliff (`jump_move right 1.0`) and break the wooden barricade (`combo z,z,z,z 0.22`).
7. **Defeat Bandits:** Dash right (`dash right 1.2`), use normal attacks (`Z`/`X`) and skills (`A`/`C`). Jump onto the upper platform (`jump_move right 0.5`) to finish the last Bandit.
8. **Enter portal (`ไป! >`):** Dash and jump right into the glowing blue portal (`dash right 0.9` + `jump_move right 0.8`).
9. **Boss fight (Berthe):**
   - Wait for the intro cutscene or skip with `escape`, then advance dialogue with `return`.
   - When prompted for Awakening, press `ctrl` (`hold ctrl 0.12`), dash right (`dash right 0.7`), and defeat Berthe with `A`, `C`, and `Z`/`X` combos.
10. **Ending dialogue:** Press `return` or `escape` (`hold escape 0.12`) to skip the final dialogue and load into **Ruben Village** at **Lv 5**.

## Faster path through the elevated input server (Katy002, 2026-12-17, about 4 min)

When the game runs as administrator, send the same keys through `brain/send.py` (see `skills/elsword-realtime-dungeon`).
Screenshot after every step and act on the prompt shown on screen:

| Prompt on screen | Command |
|---|---|
| `โปรดเคลื่อนที่ด้วยปุ่มทิศทาง` | `{"op":"hold","key":"right","sec":1.5}` |
| `กดค้างเพื่อ Dash` | `{"op":"dash","dir":"right","sec":1.5}` |
| `กระโดดเพื่อขึ้นสู่ด้านบน` / `โปรดไปจนถึงจุดใกลมาน` | `{"op":"jump","dir":"right","sec":0.9}` x3, then one more toward the yellow marker |
| Bandit cutscene, Berthe intro, Berthe ending | `{"op":"hold","key":"escape","sec":0.12}` |
| Cliff with the barricade | `jump` with `sec` 1.4 twice. A 1.0 s jump falls short |
| `โปรดลองโจมตีธรรมดาด้วยปุ่ม Z,X` and the Bandits | `{"op":"play","max_sec":30}` clears them |
| `โปรดลองโจมตีสกิลด้วยปุ่ม A,C` | face the enemy, `combo` `a` then `c`, then `z,z,z,x` |
| `ไป!` arrow | `dash` right 1.2 + `jump` right 0.8, about 3 times |
| `โจมตี Boss Monster!` | `{"op":"play","max_sec":25}` |
| `โปรดลองปลุกพลังด้วยปุ่ม Ctrl` (game pauses) | `hold ctrl 0.12`, then `dash` right + `a,c,z,z,z,x` |
| After Berthe dies | ESC, then `dash` right 1.5 -> `[Ruben Village Outskirt]` dialogue -> ESC |

- HP fell to about 40/300 during the fight. Training mode has no potions on the hotbar yet, so keep attacking.
- Level goes 1 -> 2 (barricade) -> 3 (Bandits) -> 5 (Berthe).
- In town, the `ข้ามฉาก Quest Event` popup appears: tick the box (836,535), then Confirm (917,598).

## Verify

- Capture the game window with `get_window_state(include_accessibility_tree=false, include_screenshot=true)` and confirm:
  - Top-left HUD shows **Lv 5**.
  - Top-right location shows **Ruben Village** (`เมือง Ruben`).
  - Bottom-right shows the `เริ่มต้นเจียน` / dungeon button and town minimap.
