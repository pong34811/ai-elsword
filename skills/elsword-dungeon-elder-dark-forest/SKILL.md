---
name: elsword-dungeon-elder-dark-forest
description: Use when an Elsword character must clear Elder - Dark Forest (ป่าแห่งความมืด, Lv 10~13, quest Thieves' Hideout). Wide scrolling rooms, ledge enemies, quit-dialog trap, then Hoffman.
version: 0.1.0
---

# Elder - Dark Forest (ป่าแห่งความมืด)

| Item | Value |
|---|---|
| Region / level | Elder, Lv 10~13 |
| Quests | `Thieves' Hideout` (Epic), and the `[Pupil] Beginning of an Easy Fight` count (clear Elder dungeons twice) |
| Enemies | Dark Magician (a purple mage on high ledges), Enraged Forest Fairy, bats. Boss room: the thieves' hideout full of treasure chests. |
| Katy002 (2026-12-17) | Rank **S**, MVP, 15:16. Lv 10 -> 11. The title **Bat Slayer** came automatically. |

## Enter
`เริ่มดันเจี้ยน` (1580,170) -> `Elder` (628,304) -> Dark Forest icon (868,640, purple tree) -> `ขอเข้าดันเจี้ยน (F8)` (1655,810).
- **Don't press ESC after the countdown.** ESC during loading opens `เธออยากออกจริงๆ ใช่ไหม` (leave the dungeon, and **it costs ED and item durability**).
  Confirm (875,574) is the blue button, so **never click it**. Cancel is (957,574). `hunt.py` now detects this dialog and clicks Cancel itself (`quit_dialog`).

## Clear (`brain/hunt.py`)
- `py -3.13 brain/hunt.py 180 right`, run 4–6 times. Take a screenshot after each run and check that EXP is going up.
- **The rooms are wider than the minimap. The minimap scrolls**, so the player dot sits still near x≈170 even while you're moving.
  Stuck detection compares the whole minimap thumbnail (`mini_sig`), not only the dot.
- **Enemies on high ledges** (a red dot above the green dot, dy < -10): straight up-jumps alternate with sideways jumps, and you attack in the air.
  If the dot is still there after about 20 swings, it's unreachable: skip it for 15 s and push on toward the gate (`target unreachable`).
- The devil icon with a number under the minimap counts the monsters left in the room. At 0, head for the yellow gate.
- Problems seen this run: the bot stood still for 3 minutes with a red dot right next to the player (fixed with the ledge logic), and EXP stalled at 38.7% for a long time.

## After
- Result screen: on it `hp_ratio` reads 0.00, so `hunt.py` logs `potion`, which is harmless. Click `ออก (ESC)` (1740,858), or wait for it to leave by itself.
- Back in Elder: `Thieves' Hideout 1/1` -> `เสร็จสิ้นทันที` (1458,268) -> `ยืนยัน` (858,683).
  Reward: 20,440 EXP and 4,400 ED. Katy002 went Lv 11 -> **13**.
- The next quest is `[Village] To Wally's Castle`: talk to **Hoffman** (Elder Village's Merchant).
  - On the village map (M) it's the NPC icon at (644,640). Close the map, dash right about 2.5 s up the stairs, then hold right 1.5 s.
    When `Z พูดคุย` appears, press Z. **You can talk from the platform below**. Then close the dialogue and the quest completes by itself.
  - The quest after that, `[Village] Underground Waterway` (talk to **Luichel**), is still blocked. She's on the deck right of Hoffman, and
    walking right from Hoffman's platform drops you to Ariel's plaza. No route up has been found yet. Don't guess-walk around for long: report it to the user.
- Next dungeon at Lv 13: `elsword-dungeon-elder-wally-castle`.
