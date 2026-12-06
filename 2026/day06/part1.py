#!/usr/bin/env python3
import re
import math

# Pretty print grid
def print_grid(grid):
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            print('%04d ' % grid[y][x], end='')
        print('')

def process(filename):
    # Load connections "7-4,6,2" and update lights table
    lights = []
    for line in open(filename):
        parts = re.split('-', line.strip())
        target = int(parts[0])
        srcs = [ int(x) for x in re.split(',', parts[1].strip()) ]
        if target > len(lights):
            while target >= len(lights):
                lights.append([])
        for src in srcs:
            while src >= len(lights):
                lights.append([])
            lights[target].append(src)
            lights[src].append(target)

    # Build list of ids
    ids = []
    for id in range(1, len(lights)):
        if len(lights[id]) > 0:
            ids.append(id)

    # Determine size of square grid
    size = int(math.sqrt(len(ids)))
    assert(size*size == len(ids))

    # Create empty grid
    grid = []
    for y in range(size):
        row = []
        for x in range(size):
            row.append(0)
        grid.append(row)

    # Find a corner (=2 neighbors) to start the grid
    for id in ids:
        if len(lights[id]) == 2: break  # found edge
    x = 0
    y = 0
    grid[y][x] = id
    ids.remove(id)

    # String together lights around the edge
    dx, dy = 1, 0   # start walking east
    while True:
        # move to next position
        x += dx
        y += dy
        if x == 0 and y == 0: break  # we finished the full edge

        prev = id
        for id in ids:
            if len(lights[id]) >= 4: continue  # only consider edges and corners
            if prev in lights[id]: break  # we found the next light!

        # if we reach the end, then make a 90-degree clockwise turn
        if x+dx < 0 or x+dx >= size or y+dy < 0 or y+dy >= size:
            dx, dy = -dy, dx

        # update grid
        grid[y][x] = id
        ids.remove(id)

    #print_grid(grid)

    # Fill in the grid by searching for empty spots where at least
    # two neighbors are already known
    while len(ids) > 0:
        for y in range(1, size-1):
            for x in range(1, size-1):
                if grid[y][x] == 0:  # found empty spot
                    # get neighbors
                    a = grid[y-1][x]
                    b = grid[y][x-1]
                    c = grid[y+1][x]
                    d = grid[y][x+1]

                    # must have at least 2 neighbors
                    nrNeighbors = 0
                    if a != 0: nrNeighbors += 1
                    if b != 0: nrNeighbors += 1
                    if c != 0: nrNeighbors += 1
                    if d != 0: nrNeighbors += 1
                    if nrNeighbors < 2: continue

                    # search light with these neighbors
                    found = False
                    for id in ids:
                        if a != 0 and a not in lights[id]: continue
                        if b != 0 and b not in lights[id]: continue
                        if c != 0 and c not in lights[id]: continue
                        if d != 0 and d not in lights[id]: continue
                        found = True
                        break

                    if found:
                        grid[y][x] = id
                        ids.remove(id)

    # Select middle light
    middle = grid[size//2][size//2]

    print(filename, middle)
    return middle


assert(process("example.txt") == 6)
assert(process("input.txt") == 1555)
