"""Realtime dungeon loop for Katy001 (Elsword, Ruben dungeons).

Runs inside the elevated input_server. About 5 decisions per second:
  look (screenshot) -> read HP + motion -> pick action -> press keys.
Rules (first version, simple and safe):
  - default: walk/dash right and attack (z,z,z,x)
  - skills a/s/c on their own cooldown timers
  - HP < 40%: potion slot 1 (cooldown 15 s)
  - screen frozen ~2 s while moving: jump right, then try left (stuck on wall)
  - screen frozen ~6 s: press return (dialogue / result screens)
  - stop on F12, on max_sec, or after 3 checks that look unknown (black screen)
Every 2 s a small frame is saved to run/frames/ so the team can learn from it.
"""
import os
import random
import time

from PIL import ImageChops, ImageStat

import els

tk = els.tk
RUN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "run")
FRAMES = os.path.join(RUN, "frames")

SKILLS = {"a": 7.0, "s": 9.0, "c": 5.0}  # seconds between uses (guess, tune later)


def hp_ratio(img):
    """Fraction of the slanted red HP bar (top-left HUD) that is filled."""
    w, _ = img.size
    sx = w / 1835.0
    hit = total = 0
    for x in range(165, 490, 5):
        yc = 54 - (x - 200) * 0.08
        total += 1
        for dy in (-3, 0, 3):
            r, g, b = img.getpixel((int(x * sx), int((yc + dy) * sx)))[:3]
            if r > 25 and r > 2 * g and r > 2 * b:
                hit += 1
                break
    return hit / total if total else 0.0


def motion(a, b):
    """Mean pixel change in the play area between two frames (0-255)."""
    box = (0, int(a.size[1] * 0.15), a.size[0], int(a.size[1] * 0.8))
    diff = ImageChops.difference(a.crop(box).convert("L"), b.crop(box).convert("L"))
    return ImageStat.Stat(diff).mean[0]


def brightness(img):
    return ImageStat.Stat(img.convert("L")).mean[0]


def play(max_sec=240.0):
    os.makedirs(FRAMES, exist_ok=True)
    els.focus()
    start = time.time()
    last_use = {k: 0.0 for k in SKILLS}
    last_potion = 0.0
    last_save = 0.0
    prev = None
    still_since = None
    unknown = 0
    direction = "right"
    log = []

    while True:
        now = time.time()
        if els.esc_pressed():
            return {"stop": "F12", "sec": round(now - start, 1), "log": log[-20:]}
        if now - start > max_sec:
            return {"stop": "time", "sec": round(now - start, 1), "log": log[-20:]}

        img = els.shot().resize((612, 344))  # 1/3 size: fast enough for ~5 Hz
        if now - last_save > 2.0:
            img.save(os.path.join(FRAMES, f"{int(now - start):04d}.png"))
            last_save = now

        if brightness(img) < 8:  # black screen: loading or unknown
            unknown += 1
            if unknown >= 15:  # ~3 s of black, three times the normal check
                return {"stop": "unknown_screen", "sec": round(now - start, 1), "log": log[-20:]}
            time.sleep(0.2)
            continue
        unknown = 0

        hp = hp_ratio(img)
        m = motion(prev, img) if prev is not None else 99
        prev = img
        if m < 2.0:
            still_since = still_since or now
        else:
            still_since = None
        still = (now - still_since) if still_since else 0.0

        if 0 < hp < 0.4 and now - last_potion > 15:
            tk.hold("1", 0.08)
            last_potion = now
            log.append(f"{now-start:.0f}s potion hp={hp:.2f}")

        if still > 6:
            tk.hold("return", 0.1)
            log.append(f"{now-start:.0f}s frozen -> return")
            still_since = now
            continue
        if still > 2:
            tk.jump_move(direction, 0.7)
            direction = "left" if direction == "right" and random.random() < 0.3 else "right"
            log.append(f"{now-start:.0f}s stuck -> jump {direction}")
            continue

        ready = [k for k, cd in SKILLS.items() if now - last_use[k] > cd]
        if ready and random.random() < 0.5:
            k = random.choice(ready)
            tk.hold(k, 0.08)
            last_use[k] = now
            log.append(f"{now-start:.0f}s skill {k}")
        else:
            tk.dash(direction, random.uniform(0.25, 0.5))
            tk.combo("z,z,z,x", random.uniform(0.14, 0.2))
        time.sleep(random.uniform(0.03, 0.08))
