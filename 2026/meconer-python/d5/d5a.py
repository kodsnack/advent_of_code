from itertools import   product
from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d5in.txt"

input = input_file.read_text(encoding="utf-8")

buttons = [s.removeprefix("[").removesuffix("]") for s in input.split()]

disp_val = 0

results = set()

def press_dec(press,val):
    val = val*10 + int(press)
    return val

def press_times(press,val):
    val = val* int(press[1:])
    return val

def press_div(press,val):
    val = val // int(press[1:])
    return val

def press_repl(press,val):
    idx = press.index("->")
    d1 = press[:idx]
    d2 = press[idx+2:]
    val = str(val).replace(d1,d2)
    return int(val)

def press_oct(val):
    oct_str = oct(val)
    return int(oct_str.removeprefix("0o"))

def press_bksp(val):
    s = str(val)
    s = s[:-1]
    if len(s ) == 0:
        return 0
    else: return int(s)

def do_press(presses:list[str])->int:
    val = 0
    for press in presses:
        if press.isdecimal():
            val = press_dec(press,val)
        elif press.startswith("*"):
            val = press_times(press,val)
        elif press.startswith("/"):
            val = press_div(press,val)
        elif press.find("->") >=0:
            val = press_repl(press,val)
        elif press == "oct":
            val = press_oct(val)
        elif press == "bksp":
            val = press_bksp(val)
        else:
            raise(Exception("Unknown btn"))
    return val


values = {0}
for no_of_buttons in range(1,4):
    b_presses =product(buttons,repeat=no_of_buttons)
    for b_press in b_presses:
        val = do_press(list(b_press))
        values.add(val)


print(sum(values))