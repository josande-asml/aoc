#!/usr/bin/env python3

def process(filename):
    # Load grid
    grid = []
    for line in open(filename):
        line = line.strip()
        row = [ c for c in line ]
        grid += [ row ]
    H = len(grid)
    W = len(grid[0])

    # Scan grid
    sum = 0
    for y in range(H-1):
        for x in range(W-1):
            if grid[y][x] == '#':
                maxsize = min(H-y, W-x)
                for s in range(1, maxsize):
                    if grid[y][x+s] == '#' and grid[y+s][x+s] == '#' and grid[y+s][x] == '#':
                        sum += 1

    print(filename, sum)
    return sum


assert(process("example1a.txt") == 1)
assert(process("example1b.txt") == 1)
assert(process("example1c.txt") == 1)
assert(process("example1d.txt") == 1)
assert(process("example1e.txt") == 2)
assert(process("example1f.txt") == 2)
assert(process("example1g.txt") == 2)
assert(process("example1h.txt") == 2)
assert(process("example1i.txt") == 5)
assert(process("example1j.txt") == 30)
assert(process("input.txt") == 413)
