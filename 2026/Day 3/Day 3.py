import pyperclip
import os
import sys
sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), os.path.pardir, os.path.pardir)))
import Tiles

file = open('2026/Day 3/input.txt').read()
ans1  = 0

trees = set()
lines = file.split()
for y in range(len(lines)):
    for x in range(len(lines[0])):
        if lines[y][x] == '#':
            trees.add((x, y))

found = set()
found_part_1 = set()

for t1 in trees:
    for t2 in trees:
        if t1 != t2 and t1[0] <= t2[0] and t1[1] <= t2[1]:
                x, y = t1
                dx, dy = (t2[0]-t1[0], t2[1]-t1[1])
                x3, y3 = (x-dy, y+dx)
                if (x3, y3) in trees:
                    x4, y4 = (x3+dx, y3+dy)
                    if (x4, y4) in trees:
                        square = tuple(sorted((t1, t2, (x3, y3), (x4, y4))))
                        # if square not in found:
                        found.add(square)
                        if t1[0] == t2[0] or t1[1] == t2[1]:
                            found_part_1.add(square)

print('The answer to part 1: ', len(found_part_1))
print('The answer to part 2: ', len(found))
pyperclip.copy(ans1)