#!/usr/bin/env python3

def process(filename):
    # Load program
    for program in open(filename):
        program = program.strip()
        break

    # Count frequencies
    pattern = 'roygbv'
    counts = {}
    for i in range(0, len(pattern)):
        counts[i] = 0
    for c in program:
        i = pattern.find(c)
        counts[i] += 1

    # Execute program
    pos = 0
    for c in program:
        i = pos % len(pattern)
        if counts[i] > 0:
            pos += len(pattern)
            counts[i] -= 1
        else:
            j = i + len(pattern) - 1
            while j > i and counts[j % len(pattern)] == 0:
                j -= 1
            if j == i:
                break
            pos += (j - i)
            counts[j % len(pattern)] -= 1

    print(filename, pos)
    return pos


assert(process("example2a.txt") == 32)
assert(process("example2b.txt") == 33)
assert(process("example2c.txt") == 55)
assert(process("example2d.txt") == 103)
assert(process("input.txt") == 5995)

