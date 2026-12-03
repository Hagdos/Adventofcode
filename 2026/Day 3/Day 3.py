import pyperclip

file = open('2026/Day 3/input.txt').read()
ans1 = ans2 = 0

trees = set()
lines = file.split()
for y in range(len(lines)):
    for x in range(len(lines[0])):
        if lines[y][x] == '#':
            trees.add((x, y))

for t1 in trees:
    for t2 in trees:
        if t1 != t2 and t1[0] <= t2[0] and t1[1] < t2[1]:
                x, y = t1
                dx, dy = (t2[0]-t1[0], t2[1]-t1[1])
                x3, y3 = (x-dy, y+dx)
                if (x3, y3) in trees:
                    if (x3+dx, y3+dy) in trees:
                        ans2 += 1
                        if t1[0] == t2[0] or t1[1] == t2[1]:
                            ans1 += 1

print('The answer to part 1: ', ans1)
print('The answer to part 2: ', ans2)
pyperclip.copy(ans1)