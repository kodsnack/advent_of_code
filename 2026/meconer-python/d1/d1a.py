from collections import defaultdict
from pathlib import Path


lines = Path("d1in1.txt").read_text().splitlines()
d = defaultdict(int)
for line in lines:
    n = int(line)
    d[n] += 1
srt = sorted(d.items(),  key=lambda k: k[1],reverse=True)
f = 1
for v in srt[:3]:
    f = f*v[0]
print(f)
