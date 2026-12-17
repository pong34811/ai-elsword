---
name: elsword-dungeon-ruben-white-mist-swamp
description: Use when an Elsword character must clear Ruben - White Mist Swamp (ที่ลุ่มชื้นหมอกสีขาว, Lv 7~10, quest Sacred Beast). Gear prerequisite, gates, boss, then travel to Elder.
version: 0.1.0
---

# Ruben - White Mist Swamp (ที่ลุ่มชื้นหมอกสีขาว)

| Item | Value |
|---|---|
| Region / level | Ruben, Lv 7~10 |
| Quest | `Sacred Beast`: `เคลียร์ Ruben - 'White Mist Swamp' 0/1` |
| Boss | Sacred Beast (a white dragon-like beast). Its icon on the minimap is **orange**, not red. |
| Katy002 (2026-12-17) | Run 1: rank F at 12:27, died to the boss, quest stayed 0/1. Run 2 (with gear): cleared, Lv 7 -> 8. |

## Prerequisite: gear (the reason run 1 failed)
Open the free `[Growth] Growing Adventurer's Equipment Full Set Cube` from the Tree of El reward. It's untradeable, not a cash item.
1. ESC to drop chat focus, then click the bag icon (1459,985). **Don't press `i`**: when chat has focus, it gets typed into chat.
2. Box tab (1298,203). Right-click the cube (`{"op":"click","x":..,"y":..,"button":"right"}`).
3. Equipment tab (1027,203). Right-click Top, Bottom, Gloves, Shoes and Sword one by one. The old item swaps into the same slot.
   Katy002's Combat went from 58 to 397.

## Enter
`เริ่มดันเจี้ยน` (1580,170) -> `Ruben` (628,334) -> swamp icon (about 1300,750, bottom right) -> `ขอเข้าดันเจี้ยน (F8)` (1656,812). Wait about 15 s.

## Clear (`brain/hunt.py`)
- `py -3.13 brain/hunt.py 180 right`. Run it again in 60–180 s chunks, and take a screenshot after each one.
- Some rooms have enemies on the **left**. The old `play` loop only dashes right and got stuck, which is why `hunt.py` steers by the minimap
  (red dots for monsters, a green dot for yourself, orange for the boss).
- Gates break when you attack them. When there are no targets, `hunt.py` dashes, jumps and swings `z,z,z,x`.
- The last rooms are foggy and dark green, and it's easy to misread the screen there. The boss room has an HP bar with `xN`.
- Use HP potions from quick slot 1 or 2 (`hunt.py` does this below 35% HP). The red bar is HP. **The blue number is MP.**

## After
- After the clear the game sends you straight back to Ruben and opens the **Ruben Village's Chief** dialogue. Close it with ESC or the X at (1206,688).
- The tracker shows `Sacred Beast ... 1/1`. Click `เสร็จสิ้นทันที` (1458,268), then `ยืนยัน` (858,683).
  Reward: 13,990 EXP and 1,600 ED. Katy002 went Lv 8 -> **10** and learned `Unlimited Blade` (D).
- The next quest is `[Village] From Hagus to Hoffman`: go to Elder Village.
  - The minimap's `M` button (1806,748) opens the village map. `ดู World Map` (1273,75) opens the world map.
  - **Left-click** the Elder icon (556,524) to travel. Right-click only shows a tooltip.
  - When you arrive in Elder the quest completes by itself. The next one is `Thieves' Hideout` -> `elsword-dungeon-elder-dark-forest`.
