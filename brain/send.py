"""Send one command to the elevated input_server and wait for its ack.

Usage: py -3.13 send.py '{"op":"click","x":1580,"y":170}' [timeout_sec]
"""
import json
import os
import sys
import time

RUN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "run")
cmd = json.loads(sys.argv[1])
timeout = float(sys.argv[2]) if len(sys.argv) > 2 else 30
cmd["id"] = int(time.time() * 1000)
ack_path = os.path.join(RUN, "ack.jsonl")
start = os.path.getsize(ack_path) if os.path.exists(ack_path) else 0
with open(os.path.join(RUN, "cmd.jsonl"), "a", encoding="utf-8") as f:
    f.write(json.dumps(cmd) + "\n")
end = time.time() + timeout
while time.time() < end:
    with open(ack_path, encoding="utf-8") as f:
        f.seek(start)
        for line in f:
            a = json.loads(line)
            if a.get("id") == cmd["id"] or a.get("status") == "error":
                print(json.dumps(a, ensure_ascii=False))
                sys.exit(0 if a.get("status") == "done" else 1)
    time.sleep(0.1)
print("timeout")
sys.exit(2)
