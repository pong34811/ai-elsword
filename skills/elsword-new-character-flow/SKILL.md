---
name: elsword-new-character-flow
description: Use after creating a new Elsword character. Ordered checklist from opening scene to class change, linking the detailed skills.
version: 0.1.0
---

# After a new Elsword character is created

This is the full order of work for a new character. Each step names the skill that has the click path and coordinates.
Checked live with Katy001 (Gaia server, Thai client, 2026-12-17). Class facts come from [elwiki](https://elwiki.net/w/Rune_Slayer).

## 0. Before any input
- The game (`x2_dx11.exe`) runs as administrator. Input works only from a process with the same rights.
  An OpenBot that runs as administrator works, and so does the elevated input server
  (`skills/elsword-realtime-dungeon`). Check this before you click.
- **When the user is away, never start anything that needs a UAC (admin) prompt.** Nobody can approve it, and it blocks the run.
  If no elevated input path is already running, stop and report: screenshots still work, input does not.
- One controller at a time. Check that no other agent is sending input to the game.

## 1. Create the character
Skill: `elsword-character-create`. Only the base character can be picked at creation. The class path is chosen at Lv 15.

## 2. Opening scene and training (Ruben Forest)
Skill: `elsword-training-tutorial`.
- Dialogue: Enter, or ESC to skip. Then walk, dash, jump, attack Z/X, skills A/C, Awakening Ctrl, and the boss Berthe.
- Result: the character is in Ruben Village at Lv 5.
- If a popup asks to skip the Quest Event scenes, tick `ข้ามฉาก Quest Event` and click Confirm (user rule).

## 3. First dungeon: Ruben - Tree of El
Skill: `elsword-realtime-dungeon`.
- Path in town: `เริ่มดันเจี้ยน` (1580,170) -> Tree of El icon (1078,420) -> `ขอเข้าดันเจี้ยน (F8)` (1656,812).
- Realtime loop for about 150 s. Katy001 got rank S in 2:42, and both starter quests went to 1/1.

## 4. Turn in the starter quests (and Title popup if it appears)
- Katy002 (2026-12-17) got **no** Title popup. The guide hand pointed at the yellow `เสร็จสิ้นทันที` next to the quest tracker (1461,268).
  Click it, then `ยืนยัน` (858,683) in the `เสร็จสิ้นเควส` window. Do the same for the second quest (it moves up to the same row).
  The rewards are EXP, ED and items, at no cost. Katy002 went Lv 5 -> Lv 7 (EXP 18.5%). Next quest: `Sacred Beast` -> `White Mist Swamp`.
- If the Title popup appears instead (Katy001), skill: `elsword-title`.
- `ใช้งาน Title เดี๋ยวนี้หรือไม่?` -> Confirm opens the Character window. Follow the guide hand: it points at `เสร็จทันที` (complete quest), then the reward `ยืนยัน`.
- Equip the best owned Title. For Katy001: Poru Slayer is better than Anne's Gift. Katy001 reached Lv 7 here.

## 5. Level 7 to 15 (story dungeons)
Skill: `elsword-play-katy001`, plus the realtime loop.
- Follow the quest tracker on the right (e.g. `Sacred Beast` -> Ruben `White Mist Swamp`), then the next region (Elder).
- One skill per dungeon, in story order:

| # | Dungeon | Lv | Skill |
|---|---|---|---|
| 1 | Ruben - Tree of El | 1~5 | `elsword-dungeon-ruben-tree-of-el` |
| 2 | Ruben - White Mist Swamp | 7~10 | `elsword-dungeon-ruben-white-mist-swamp` (open the gear cube first) |
| 3 | Elder - Dark Forest | 10~13 | `elsword-dungeon-elder-dark-forest` |
| 4 | Elder - Wally's Castle | 13~16 | `elsword-dungeon-elder-wally-castle` (not cleared yet) |
- Re-check the HUD level and the quest tracker after every clear. Report them from the screen, not from the loop log.

## 6. Class change (path depends on the target class)
| Line | 1st job (Lv 15) | 2nd job (Lv 35) | Lv 70 | 3rd job (Lv 99) |
|---|---|---|---|---|
| 1 Physical | Sword Knight | Lord Knight | Transcendence | **Knight Emperor** (Katy001 target) |
| 2 Magical | Magic Knight | Rune Slayer | Transcendence | **Rune Master** |
| 3 Physical | Sheath Knight | Infinity Sword | Transcendence | Immortal |
| 4 Magical | Root Knight | Sacred Templar | Transcendence | Genesis |

- At Lv 15, accept the advancement quest for the line the user named. For Rune Master that is **Magic Knight**
  (elwiki: "Achieve Level 15 - Accept Magic Knight class advance quest", first step "Enter Bethma Village").
- Rune Slayer at Lv 35: quests in Altera and Feita (Nasod Foundry, Altera Core, Underground Chapel).
- Every advancement can also be bought in the Item Mall (e.g. `Magic Knight's Discovery`). **Never buy it** without the user's explicit approval. Use the quest path.
- Choosing a line is hard to undo. Read the quest name on screen and match it to the line in the table before you accept.

## 7. Record the character
- Update `docs/<name>-character.md` with values read from the screen: level, EXP %, location, quests, Title, target class.
- Do not commit screenshots that show the character or account name (`brain/run/` and `docs/run-notes/` are gitignored).

## Stop rules
- 3 unknown screens in a row: stop and report.
- Cash shop, purchase, paid slot, or delete-character prompt: stop and ask the user.
- Input not reaching the game (no elevated path) while the user is away: stop and report. Do not request admin.
