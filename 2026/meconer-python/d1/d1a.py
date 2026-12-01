from collections import defaultdict
from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d1in1.txt"

lines = input_file.read_text(encoding="utf-8").splitlines()

d = defaultdict(int)
for line in lines:
    n = int(line)
    d[n] += 1
srt = sorted(d.items(),  key=lambda k: k[1],reverse=True)
f = 1
for v in srt[:3]:
    f = f*v[0]
print(f)
