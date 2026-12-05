from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d5in.txt"

input = input_file.read_text(encoding="utf-8")

buttons = [s.removeprefix("[").removesuffix("]") for s in input.split()]

disp_val = 0

results = set()

def press_dec(press,val):
    t_val = val*10 + int(press)
    if t_val <10000:
        return t_val
    return val

def press_times(press,val):
    t_val = val* int(press[1:])
    if t_val <10000:
        return t_val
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
    t_val =  int(oct_str.removeprefix("0o"))
    if t_val <10000:
        return t_val
    return val

def press_bksp(val):
    return val //10

def do_press(press:str,val)->int:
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
last_len = 0
tried_start_values = set()
while len(values ) > last_len:
    last_len = len(values)
    next_values = values.copy()
    for val in values:
        if val in tried_start_values:
            continue
        tried_start_values.add(val)
        for button in buttons:
            next_val = do_press(button,val)
            next_values.add(next_val)
    values = next_values
    


print(sum(values))