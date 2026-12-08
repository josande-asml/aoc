#!/usr/bin/env python3

def process(filename):
    # Load instructions
    locations = {}
    while 'SHOVEL' not in locations:
        for line in open(filename):
            parts = line.strip().split()
            assert(parts[1] == 'is')
            if parts[0] in locations: continue

            if parts[2] == 'at':
                coor = [int(x) for x in parts[3].split(',')]
                locations[parts[0]] = coor
                #print(parts[0], 'is at', coor)
            elif parts[3] == 'from':
                a = parts[4]
                if a in locations:
                    delta = [int(x) for x in parts[2].split(',')]
                    locations[parts[0]] = [
                        locations[a][0] + delta[0],
                        locations[a][1] + delta[1]
                    ]
                    #print(parts[0], 'is', delta, 'from', a, 'at', locations[parts[0]])
            elif parts[2] == 'between' and parts[4] == 'and':
                a = parts[3]
                b = parts[5]
                if a in locations and b in locations:
                    locations[parts[0]] = [
                        (locations[a][0] + locations[b][0])//2,
                        (locations[a][1] + locations[b][1])//2
                    ]
                    #print(parts[0], 'is between', a, 'and', b, 'at', locations[parts[0]])
            else:
                print('Unknown instruction:', line)
                exit()

    print(filename, locations['SHOVEL'])
    return locations['SHOVEL']


assert(process("example.txt") == [10185,13797])
assert(process("input.txt") == [13456,19556])
