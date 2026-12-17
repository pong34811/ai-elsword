"""Minimap-guided dungeon driver (runs non-elevated, sends input via input_server).

Each tick: screenshot -> read the room minimap -> move toward the nearest red
dot (monster) and attack it; with no red dots, push right toward the gate.
Drinks quick-slot 1/2 when HP is low. Stops on F12, max_sec, or ~4 s of black.

Usage: py -3.13 hunt.py [max_sec] [right|left]   (direction to push when no monster is seen)
"""
import json
import os
import sys
import time

import els
from realtime_play import brightness, hp_ratio

RUN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "run")
MINI = (1510, 760, 1822, 905)  # room minimap box in client pixels (1835x1032)
SKILLS = {"a": 7.0, "s": 9.0, "c": 5.0, "d": 16.0}


def send(cmd, timeout=15):
    cmd["id"] = int(time.time() * 1000)
    ack = os.path.join(RUN, "ack.jsonl")
    start = os.path.getsize(ack)
    with open(os.path.join(RUN, "cmd.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(cmd) + "\n")
    end = time.time() + timeout
    while time.time() < end:
        with open(ack, encoding="utf-8") as f:
            f.seek(start)
            for line in f:
                if json.loads(line).get("id") == cmd["id"]:
                    return
        time.sleep(0.05)


def in_town(img):
    """The blue `เริ่มดันเจี้ยน` button (top right) only shows in town."""
    pts = [img.getpixel(p)[:3] for p in ((1510, 155), (1650, 185), (1515, 185))]
    return all(r < 40 and g > 130 and b > 200 for r, g, b in pts)


def quit_dialog(img):
    """ESC menu `เธออยากออกจริงๆ ใช่ไหม` (Confirm blue / Cancel grey); Confirm = leave + ED cost."""
    c, k = img.getpixel((875, 574))[:3], img.getpixel((957, 574))[:3]
    return c[0] < 40 and 140 < c[1] < 190 and c[2] > 200 and 100 < k[0] < 135 and 125 < k[2] < 160


def mini_sig(img):
    """Coarse grey thumbnail of the minimap. The minimap scrolls with the player in wide
    rooms, so the player dot alone can sit still while we are actually moving."""
    return list(img.crop(MINI).convert("L").resize((40, 14)).getdata())


def dots(img):
    """Return (player_xy or None, [monster xy]) from the minimap: red dots + orange boss icon."""
    mini = img.crop(MINI).convert("RGB")
    w, h = mini.size
    px = mini.load()
    reds, greens = [], []
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            r, g, b = px[x, y]
            if r > 200 and g < 60 and b < 60:
                reds.append((x, y))
            elif r > 230 and 110 < g < 160 and b < 40:  # orange boss icon
                reds.append((x, y))
            elif g > 200 and r < 120 and b < 160:
                greens.append((x, y))
    player = None
    if greens:
        player = (sum(p[0] for p in greens) / len(greens), sum(p[1] for p in greens) / len(greens))
    return player, reds


def hunt(max_sec=120.0, go="right"):
    t0 = time.time()
    last_skill = {k: 0.0 for k in SKILLS}
    last_pot, pot_slot, dark_since, log = 0.0, "1", None, []
    stuck, last_x, last_sig = 0, None, None
    melee, ignore_until = 0, 0.0  # melee ticks on the current target; skip unreachable ones
    while time.time() - t0 < max_sec:
        if els.esc_pressed():
            log.append("F12"); break
        img = els.shot()
        now = time.time()
        if brightness(img) < 12:
            dark_since = dark_since or now
            if now - dark_since > 4:
                log.append(f"{now - t0:.0f}s black -> stop"); break
            time.sleep(0.3); continue
        dark_since = None
        if in_town(img):  # never press keys in town: Z talks to NPCs
            log.append(f"{now - t0:.0f}s town -> stop"); break
        if quit_dialog(img):  # never Confirm: it leaves the dungeon
            send({"op": "click", "x": 957, "y": 574})
            log.append(f"{now - t0:.0f}s quit dialog -> cancel"); continue
        hp = hp_ratio(img)
        if hp < 0.35 and now - last_pot > 12:
            send({"op": "hold", "key": pot_slot, "sec": 0.1})
            log.append(f"{now - t0:.0f}s hp {hp:.2f} -> potion {pot_slot}")
            pot_slot = "2" if pot_slot == "1" else "1"
            last_pot = now
        player, reds = dots(img)
        if not player:
            send({"op": "combo", "seq": "z,z,x", "gap": 0.2}); continue
        # stuck = neither the player dot nor the (scrolling) minimap moved since last tick
        sig = mini_sig(img)
        moved = last_x is None or abs(player[0] - last_x) >= 2 or \
            sum(abs(a - b) for a, b in zip(sig, last_sig)) / len(sig) > 3
        stuck = 0 if moved else stuck + 1
        last_x, last_sig = player[0], sig
        if now < ignore_until:
            reds = []
        if not reds:
            melee = 0
            if stuck >= 6:
                go = "left" if go == "right" else "right"
                log.append(f"{now - t0:.0f}s stuck -> turn {go}")
                stuck = 0
            send({"op": "dash", "dir": go, "sec": 0.8})
            send({"op": "jump", "dir": go, "sec": 1.3 if stuck >= 2 else 0.6})
            send({"op": "combo", "seq": "z,z,z,x", "gap": 0.22})  # breaks stage gates
            continue
        tx, ty = min(reds, key=lambda p: abs(p[0] - player[0]) + abs(p[1] - player[1]))
        dx, dy = tx - player[0], ty - player[1]
        side = "right" if dx > 0 else "left"
        if abs(dx) > 14:
            if dy < -8 or stuck >= 2:  # higher ledge, or a step blocks the dash
                send({"op": "jump", "dir": side, "sec": 1.3})
            else:
                send({"op": "dash", "dir": side, "sec": 0.5})
            continue
        stuck = 0  # in melee range: standing still is expected
        melee += 1
        if melee > 20:  # ~20 swings without the dot going away: unreachable, go on
            ignore_until, melee = now + 15, 0
            log.append(f"{now - t0:.0f}s target unreachable -> push {go} 15s"); continue
        if dy < -10:  # target on a ledge above: alternate a straight and a sideways jump
            if melee % 2:
                send({"op": "hold", "key": "up", "sec": 0.2})
            else:
                send({"op": "jump", "dir": side, "sec": 0.7})
            send({"op": "combo", "seq": "z,z,z", "gap": 0.18}); continue
        if dy > 12:  # target below: drop through the platform
            send({"op": "hold", "key": "down", "sec": 0.3}); continue
        send({"op": "hold", "key": side, "sec": 0.06})
        ready = [k for k, cd in SKILLS.items() if now - last_skill[k] > cd]
        if ready:
            last_skill[ready[0]] = now
            send({"op": "combo", "seq": ready[0] + ",z,z,z,x", "gap": 0.22})
        else:
            send({"op": "combo", "seq": "z,z,z,x", "gap": 0.22})
    return {"sec": round(time.time() - t0, 1), "log": log[-25:]}


if __name__ == "__main__":
    a = sys.argv[1:]
    print(json.dumps(hunt(float(a[0]) if a else 120, a[1] if len(a) > 1 else "right"), ensure_ascii=False))
