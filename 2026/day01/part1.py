#!/usr/bin/env python3

def process(filename):
    # Load IDs in dictionary and count number of occurances
    counts = {} 
    for line in open(filename):
        id = int(line.strip())
        if id in counts:
            counts[id] += 1
        else:
            counts[id] = 1
    
    # Created new ID list sorted by descending number of occurances
    idlist = sorted(counts, key=counts.get, reverse=True)
    
    # Calculate product of 3 most frequent IDs
    product = idlist[0] * idlist[1] * idlist[2]
    print(filename, product)
    return product


assert(process("example.txt") == 186276)
assert(process("input.txt") == 30132480)
