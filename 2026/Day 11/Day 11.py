import pyperclip

def evaluate(acc, line):
    if len(line) < 6:
        return process(acc, line)
    if eval(''.join(line[6:])):
        return process(acc, line)
    return acc

def process(acc, line):
    if line[3] == '+':
        return acc + int(line[4])
    if line[3] == '-':
        return int(line[2]) - acc
    assert False, line

file = open('2026/Day 11/input.txt').readlines()

data = [x.strip().split() for x in file]

acc = 2026
for line in data:
    acc = evaluate(acc, line)

print('The answer to part 1: ', acc)
# print('The answer to part 2: ', ans2)
pyperclip.copy(acc)