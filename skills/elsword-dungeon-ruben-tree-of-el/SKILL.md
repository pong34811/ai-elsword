---
name: elsword-dungeon-ruben-tree-of-el
description: Use when an Elsword character must clear Ruben - Tree of El (ต้นไม้El, Lv 1~5, quest Protect the El). Entry path, layout and the command that clears it.
version: 0.1.0
---

# Ruben - Tree of El (ต้นไม้El)

| Item | Value |
|---|---|
| Region / level | Ruben, Lv 1~5. It's the first dungeon after `elsword-training-tutorial`. |
| Quests | `Protect the El`, `[Growth] Growing Adventurer's Equipment` |
| Results | Katy001 Lv 5: rank S, 2:42. Katy002 Lv 5: cleared with `play` 160 s (2026-12-17). |

## Before
- Start the elevated input server: see `elsword-realtime-dungeon` (one UAC prompt, user approves).
- Start in Ruben Village. Close any NPC dialogue first, because Z talks to NPCs in town.

## Enter
1. `เริ่มดันเจี้ยน` (1580,170) -> region `Ruben` (628,334) -> Tree of El icon (1078,420).
2. `ขอเข้าดันเจี้ยน (F8)` (1656,812). A 3-2-1 countdown starts.
3. Wait about 15 s. **Don't press ESC while it loads**: that opens the quit dialog (see `elsword-dungeon-elder-dark-forest`).

## Clear
- `py -3.13 brain/send.py '{"op":"play","max_sec":160}' 200`, which dashes right and attacks.
- The rooms are short and go left to right, and the enemies are weak, so dashing right is enough here.
- Gates: the gate between stages breaks when you attack it (`กรุณาวาร์ปไปที่ Stage ต่อไปโดยการทำลายประตู`). Pressing ↑ does nothing.

## After
- The result screen closes by itself (`ออกโดยอัตโนมัติ`), or click `ออก (ESC)` (1740,858).
- In town: the quest tracker shows the yellow `เสร็จสิ้นทันที` (1458,268) -> `ยืนยัน` (858,683), once per quest.
  Katy002 went Lv 5 -> 7. Then **open the free `[Growth]` gear cube** before the next dungeon (see `elsword-dungeon-ruben-white-mist-swamp`).
