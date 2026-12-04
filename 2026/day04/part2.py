#!/usr/bin/env python3

def barcode(code):
    for partsize in range(1, len(code)):
        isValid = True
        trial = list(code)
        for i in range(partsize, len(trial)):
            if trial[i] == '?': continue
            if trial[i % partsize] == '?':
                trial[i % partsize] = trial[i]
            elif trial[i % partsize] != trial[i]:
                isValid = False
        if isValid:
            return partsize
    return len(code)

def process(filename):
    # Load barcodes pieces and glue together
    code = ''
    for line in open(filename):
        code += line.strip()

    sum = barcode(code)
    print(filename, sum)
    return sum

assert(process("example2.txt") == 16)
assert(process("input.txt") == 1984)
