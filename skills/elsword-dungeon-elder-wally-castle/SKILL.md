---
name: elsword-dungeon-elder-wally-castle
description: Use when an Elsword character must run Elder - Wally's Castle (ปราสาทของ Wally, Lv 13~16). Entry only so far; not yet cleared by the bot.
version: 0.1.0
---

# Elder - Wally's Castle (ปราสาทของ Wally)

**Status: not cleared yet.** On 2026-12-17 the user stopped the run when the bot was about to enter (Katy002 Lv 13, EXP 15.6%).
Fill in this skill after the first real run.

| Item | Value |
|---|---|
| Region / level | Elder, Lv 13~16. Lore: the castle of the corrupt lord Wally, where he hides Nasod. |
| Quest | `[Pupil] Beginning of an Easy Fight` (clear Elder dungeons twice). It's also the leveling route to Lv 15 for the class change. |
| Boss (picture in the dungeon list) | A big Nasod robot (red eye) |

## Enter
`เริ่มดันเจี้ยน` (1580,170) -> `Elder` (628,304) -> castle icon (1235,500) -> `ขอเข้าดันเจี้ยน (F8)` (1655,810).
- There's also a `Start Now (F7)` button (1655,760). Not tested, and it may put you in a party with other people, so use F8 as before.
- Wait about 15 s **without pressing ESC** (see the quit dialog in `elsword-dungeon-elder-dark-forest`).

## Plan for the first run
- `py -3.13 brain/hunt.py 120 right`. **Take a screenshot after every chunk.** The user found the last run "playing badly", so check the screen often.
- Record: the room layout (wide or not, ledges), enemy types, the boss and its patterns, time and rank, EXP before and after.
- If the bot sits still or makes no EXP progress for 2 chunks in a row, stop and report. Don't keep running it.

## Leveling to 15
- The Magic Knight class change opens at Lv 15 (`elsword-new-character-flow` step 6). **Never buy class-change items from the Item Mall.**
