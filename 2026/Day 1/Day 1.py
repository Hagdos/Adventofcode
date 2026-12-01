import pyperclip
from collections import defaultdict

file = open('2026/Day 1/input.txt').readlines()

counts = defaultdict(int)
for x in file:
    counts[int(x.strip())] += 1

highest = sorted(counts.keys(), key=lambda v: counts[v], reverse=False)

ans1 = highest[-1]*highest[-2]*highest[-3]
ans2 = highest[0]*highest[1]*highest[2]

print('The answer to part 1: ', ans1)
print('The answer to part 2: ', ans2)
pyperclip.copy(ans1)