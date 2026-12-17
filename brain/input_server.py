"""Elevated input server for Elsword.

Why: the game runs as administrator, so Windows (UIPI) drops keyboard/mouse
input sent from a normal process. Start this ONE process as administrator
(one UAC prompt); other tools then queue commands by appending JSON lines to
brain/run/cmd.jsonl and read results from brain/run/ack.jsonl.

Commands (one JSON object per line):
  {"id": 1, "op": "click", "x": 1580, "y": 170}
  {"id": 2, "op": "hold", "key": "right", "sec": 1.0}
  {"id": 3, "op": "combo", "seq": "z,z,z,x", "gap": 0.2}
  {"id": 4, "op": "dash", "dir": "right", "sec": 0.8}
  {"id": 5, "op": "jump", "dir": "right", "sec": 0.8}
  {"id": 6, "op": "play", "max_sec": 240}      # realtime dungeon loop
  {"id": 7, "op": "quit"}
F12 at any time stops a running "play" loop.
"""
import json
import os
import time
import traceback

import els
import realtime_play

RUN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "run")
CMD = os.path.join(RUN, "cmd.jsonl")
ACK = os.path.join(RUN, "ack.jsonl")


def ack(obj):
    obj["t"] = time.strftime("%H:%M:%S")
    with open(ACK, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


def run(cmd):
    tk = els.tk
    op = cmd["op"]
    if op == "click":
        els.click(int(cmd["x"]), int(cmd["y"]), button=cmd.get("button", "left"))
    elif op == "move":
        els.move(int(cmd["x"]), int(cmd["y"]))
    elif op == "hold":
        els.focus(); tk.hold(cmd["key"], float(cmd.get("sec", 0.08)))
    elif op == "combo":
        els.focus(); tk.combo(cmd["seq"], float(cmd.get("gap", 0.2)))
    elif op == "dash":
        els.focus(); tk.dash(cmd["dir"], float(cmd.get("sec", 0.8)))
    elif op == "jump":
        els.focus(); tk.jump_move(cmd["dir"], float(cmd.get("sec", 0.8)))
    elif op == "play":
        return realtime_play.play(max_sec=float(cmd.get("max_sec", 240)))
    else:
        raise ValueError(f"unknown op {op}")
    return "ok"


def main():
    os.makedirs(RUN, exist_ok=True)
    open(CMD, "a").close()
    pos = os.path.getsize(CMD)  # ignore old commands
    ack({"id": 0, "status": "ready", "admin": bool(__import__("ctypes").windll.shell32.IsUserAnAdmin())})
    while True:
        with open(CMD, "r", encoding="utf-8") as f:
            f.seek(pos)
            lines = f.readlines()
            pos = f.tell()
        for line in lines:
            line = line.strip()
            if not line:
                continue
            try:
                cmd = json.loads(line)
                if cmd.get("op") == "quit":
                    ack({"id": cmd.get("id"), "status": "bye"})
                    return
                res = run(cmd)
                ack({"id": cmd.get("id"), "status": "done", "result": res})
            except Exception as e:  # keep serving
                ack({"id": None, "status": "error", "error": repr(e), "tb": traceback.format_exc()[-400:]})
        time.sleep(0.05)


if __name__ == "__main__":
    main()
