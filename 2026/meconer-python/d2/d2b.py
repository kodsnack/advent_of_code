from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d2in1.txt"

program = input_file.read_text(encoding="utf-8")

s= "roygbv"

dists = {}

for idx1 in range(len(s)):
    for idx2 in range(len(s)):
        s1 = s[idx1]
        s2 = s[idx2]
        key = (s1,s2)
        dist = (idx2 -idx1 - 1) %len(s) +1
        dists[key] = dist

order = "oygbvr"
sprog = sorted(program, key=order.index,reverse=True)
sprog = "".join(sprog)
program = "r"+sprog

d = 0
for idx in range(len(program)-1):
    s1 = program[idx]
    s2 = program[idx+1]
    dist = dists[(s1,s2)]
    d += dist
print(d)
