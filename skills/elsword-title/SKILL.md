---
name: elsword-title
description: Use when an Elsword Title popup appears or a Title must be viewed/compared/equipped. Click path, panels, stats.
version: 0.1.0
---

# Elsword Title (ฉายา)

A Title is a free badge that is shown above the character's head. It gives stats. One Title can be equipped at a time.
Titles unlock from quests and dungeon clears. Equipping or changing a Title is free and can be undone.
Learned live on Katy001 on 2026-12-17. Coordinates are for the 1835x1032 game client.
Input goes through the elevated server; see `skills/elsword-realtime-dungeon/SKILL.md`.

## Screens and coordinates
| Screen | What you see | Control (x,y) |
|---|---|---|
| Popup `ใช้งาน Title เดี๋ยวนี้หรือไม่?` | appears after a Title unlocks (e.g. after the Tree of El clear) | Confirm (874,574), Cancel (944,574) |
| Character window | opens after Confirm. The Title badge and name are top-right in the header | Title button under the badge (800,322), close X (903,174) |
| Title window | tabs `Shared` (500,252) / `Character` (620,252) / `Favorite` (740,252). The search box and the list are in the middle | equip button `ทำการติดตั้ง` (708,836) |
| Detail panel | opens to the right when a list row is clicked: `[Option]` stats, `[เงื่อนไขการครอบครอง]` (how to get it), `ฉายาทำการติดตั้งแล้ว` if it is already equipped | - |
| Title Switching panel | 4 slots around an arrow icon. Holds Favorite Titles for quick switching (Favorite = click the star on a row, max 20) | save button `บันทึก` |

Row colours: white = owned. Grey with `(สามารถรับได้)` = not owned yet; it shows the condition. Red `???` = hidden.
Rows in the Shared list for Katy001: `(ไม่มีชื่อเรียก)` (none) at y≈368, Anne's Gift y≈398, El Search Party y≈426, Poru Slayer y≈456 (x≈680).

## Steps: equip the best Title
1. Popup `ใช้งาน Title เดี๋ยวนี้หรือไม่?`: Confirm only when the user asked for Title work. Otherwise leave the popup and report it.
2. Confirm opens the Character window. A first-time guide hand may point at the quest tracker's `เสร็จทันที` (complete quest) button.
   Click what the hand points at. The quest-complete reward dialog follows; claim it with `ยืนยัน` (858,682).
3. Click the Title button (800,322). The Title window opens. Open the `Shared` tab (Titles are shared by all characters on the account), then the `Character` tab.
4. Click each owned (white) row and read its detail panel. Compare `[Option]`. Pressing `Tab` compares a Title with the one that is equipped.
5. Select the best row, click `ทำการติดตั้ง` (708,836), and verify:
   - the badge and name in the Character window header change
   - Defensive or Combat changes by the Title's stats
   - the badge shows above the character in town
6. Close the window with X (903,174).

## Titles seen (Katy001)
| Title | Stats | How to get |
|---|---|---|
| Anne's Gift | Phys/Mag Atk +10, HP +190 (max 50% of max HP) | clear Tree of El |
| Poru Slayer | Phys/Mag Atk +15, damage taken -2%, Defensive +12 (scales with gear) | clear Ruben Region dungeons |
| El Search Party, นักสาวาน, Seeker of Secrets, ... | not owned yet | shown in grey rows |

Equipped now: **Poru Slayer** (Defensive went from 1,166 to 1,178). Early on, pick Atk + damage reduction over a small flat HP bonus.

## Pitfalls
- Grey `(สามารถรับได้)` rows are not owned. Equipping them does nothing; read the condition instead.
- `(7 Days)` / `(7 วัน)` Titles expire. Prefer permanent ones for a long-term setup.
- The Character window header can show an older level (it showed Lv.5 while the HUD said Lv 7). Trust the HUD.
- Never buy Titles or use cash items for them without the user's approval.
