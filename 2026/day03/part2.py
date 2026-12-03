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

                #         |----dx----|
                #
                #         #--__           -+-
                #        |     --__        dy
                #       |          --#    -+-
                #      |            |
                #     |            |
                #    |            |
                #   #--__        |
                #        --__   |
                #            --#

                for dy in range(H-y):
                    for dx in range(1, W-x):
                        yy = y + dy
                        xx = x + dx
                        if yy < 0 or yy >= H: continue
                        if xx < 0 or xx >= W: continue
                        if grid[yy][xx] != '#': continue

                        yy = y + dy + dx
                        xx = x + dx - dy
                        if yy < 0 or yy >= H: continue
                        if xx < 0 or xx >= W: continue
                        if grid[yy][xx] != '#': continue

                        yy = y + dx
                        xx = x - dy
                        if yy < 0 or yy >= H: continue
                        if xx < 0 or xx >= W: continue
                        if grid[yy][xx] != '#': continue

                        sum += 1

    print(filename, sum)
    return sum


assert(process("example2a.txt") == 1)
assert(process("example2b.txt") == 1)
assert(process("example2c.txt") == 1)
assert(process("example2d.txt") == 1)
assert(process("example2e.txt") == 6)
assert(process("example2f.txt") == 6)
assert(process("example2g.txt") == 5)
assert(process("example2h.txt") == 196)
assert(process("input.txt") == 2467)
