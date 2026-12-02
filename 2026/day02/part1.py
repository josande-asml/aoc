#!/usr/bin/env python3

def process(filename):
    # Load program
    for program in open(filename):
        program = program.strip()
        break

    # Execute program
    pattern = 'roygbv'
    pos = 0
    for c in program:
        i = pattern.find(c)
        if i <= pos % len(pattern):
            i += len(pattern)
        pos += (i - (pos % len(pattern)))

    print(filename, pos)
    return pos


assert(process("example1a.txt") == 16)
assert(process("example1b.txt") == 11)
assert(process("example1c.txt") == 30)
assert(process("example1d.txt") == 35)
assert(process("input.txt") == 3686)
