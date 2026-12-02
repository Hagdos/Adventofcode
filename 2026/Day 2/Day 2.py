import pyperclip

ans1 = ans2 = 0
data = open('2026/Day 2/input.txt').read().strip()

def part1(data):
    ans1 = 0
    loc = {l: n for n, l in enumerate(['r', 'o', 'y', 'g', 'b', 'v'])}
    current = 0
    for l in data:
        ans1 += (loc[l]-current-1) % 6 + 1
        current = loc[l]
    return ans1


def part2(data):
    missingends = 0
    ans2 = 1 # Start at one to compensate for starting at red.
    
    for letter in ['r', 'v', 'b', 'g', 'y', 'o']:
        count = data.count(letter)
        ans2 -= 1 # -1 because stepping between letters is only 5 instead of 6. Even if there's no letter; it's a step of 4.
        if count:
            ans2 += 6*count 
            missingends = 0
        else:
            missingends += 1
    ans2 += missingends
    return ans2
    # This could be even faster; just 6*len(data)-5 + missingends...

assert part2("rybryb") == 32, f"{part2("rybryb")}"
assert part2("vrvbvg") == 33, f"{part2("vrvbvg")}"
assert part2("groovyyoyo") == 55
assert part2("roygbvroygbvroygbv") == 103

print('The answer to part 1: ', part1(data))
print('The answer to part 2: ', part2(data), 5575)
pyperclip.copy(ans1)