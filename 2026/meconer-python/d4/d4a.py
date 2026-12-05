from itertools import   product
from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d4in1.txt"

lines = input_file.read_text(encoding="utf-8").splitlines()

letters = "roygbv"

def is_matching(s:str,t_s:str):
    l = len(s)
    r_t = l // len(t_s)+1
    t_s_l = list(t_s)*r_t
    t_s_s = "".join(t_s_l)[:l]
    ok = True
    for i in range(len(s)):
        if s[i] == "?":
            continue
        if s[i] != t_s_s[i]:
            ok = False
            break
    return ok

def get_count(s):
    l = len(s)
    t_l = 1
    while True:
        t_s=[" "]*t_l
        for p in range(t_l):
            t_s_l_s = product(letters,repeat=t_l)
            for t_s_l in t_s_l_s:
                if is_matching(s,"".join(t_s_l)):
                    return(t_l)
        t_l += 1
        
    

cnt = 0
for line in lines:
    c = get_count(line)
    cnt += c
    print(f"Total: {cnt}, Cnt: {c} - Line: {line}")
print(cnt)