import pyperclip
from collections import defaultdict

def evaluate_range(ranges, line):
    if len(line) < 6:
        return {process_range(range, line): i for range, i in ranges.items()}

    newranges = defaultdict(int)
    for range, i in ranges.items():

        x = int(line[8])
        if line[7] == '<': # acc < x
            if range[0] < x <= range[1]:                            # if x is inside the range; split the range
                newranges[process_range([range[0], x-1], line)] += i    # Do process for the range lowerlimit ... x-1
                newranges[(x, range[1])] += i                     # Don´t process for the range x .. upperlimit
            elif range[0] >= int(x):                      # If x is below the range; simply copy the range
                newranges[range] += i
            else:                                               # If x is above the range; process the entire range
                newranges[process_range(range, line)] += i

        elif line[7] == '>': # acc > x # TODO check the logic and the +/- 1s here
            if range[0] <= x < range[1]:                            # if x is inside the range; split the range
                newranges[(range[0], x)] += i    # Do process for the range lowerlimit ... x-1
                newranges[process_range([x+1, range[1]], line)] += i                  # Don´t process for the range x .. upperlimit
            elif range[1] <= int(x):                      # If x is below the range; simply copy the range
                newranges[range] += i
            else:                                               # If x is above the range; process the entire range
                newranges[process_range(range, line)] += i

    return newranges

def process_range(range, line):
    return tuple(sorted([process(range[i], line) for i in [0, 1]]))

def process(acc, line):
    if line[3] == '+':
        return acc + int(line[4])
    if line[3] == '-':
        return int(line[2]) - acc
    assert False, line

def solve(ranges, lines):
    for i, line in enumerate(lines[:]):
        ranges = evaluate_range(ranges, line)

    return ranges



file = open('2026/Day 11/input.txt').readlines()

data = [x.strip().split() for x in file]

ranges = {(2026, 2026): 1}
ranges = solve(ranges, data)
ans1 = list(ranges.keys())[0][0]

inf = 1e20
ranges = {(-inf, inf): 1}
ranges = solve(ranges, data)

ans2 = 0
for range, i in ranges.items():
    if range[0] <= 2026 <= range[1]:
        ans2 += i

print('The answer to part 1: ', ans1)
print('The answer to part 2: ', ans2)
pyperclip.copy(ans2)