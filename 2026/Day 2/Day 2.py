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
    jump = False
    ans2 = 1 # Start at one to compensate for starting at red.
    
    for letter in ['r', 'v', 'b', 'g', 'y', 'o']:
        count = data.count(letter)
        if count:
            if jump:    # Compensate for jumping over a letter.
                ans2 -= 1
            ans2 += 6*count-1 # -1 because you jump from the previous letter
            jump = False
        else:
            jump = True
    return ans2

assert part2("rybryb") == 32
assert part2("vrvbvg") == 33
assert part2("groovyyoyo") == 55
assert part2("roygbvroygbvroygbv") == 103

print('The answer to part 1: ', part1(data))
print('The answer to part 2: ', part2(data), 5575)
pyperclip.copy(ans1)