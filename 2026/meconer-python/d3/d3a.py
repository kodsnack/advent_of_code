from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d3in1.txt"

lines = input_file.read_text(encoding="utf-8").splitlines()


grid = [list(line) for line in lines]

w = len(grid[0])
h = len(grid)

sq_cnt = 0
for r in range(h-1):
    for c in range(w-1):
        if grid[r][c] != "#":
            continue
        r_left = h-r
        c_left = w-c
        min_left = min(r_left,c_left)
        for d in range(1,min_left):
            corners = [
                grid[r][c+d],
                grid[r+d][c],
                grid[r+d][c+d]
            ]
            if all(c=="#" for c in corners):
                sq_cnt += 1

print(sq_cnt)
