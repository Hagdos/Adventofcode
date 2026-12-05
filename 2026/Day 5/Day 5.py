import sys
sys.setrecursionlimit(10**5) # Needed because it's depth-first. Breadth-first would be better for part 1

file = open('2026/Day 5/input.txt').read()

data = [x.strip('[]')for x in file.strip().split(' ')]

def findnext(number, depth):
    for instruction in data:
        if instruction.isdigit():
            if number == '0':
                newnumber = instruction
            else:
                newnumber = number + instruction
        elif instruction[0] == '*':
            newnumber = str(int(number)*int(instruction[1:]))
        elif instruction[0] == '/':
            newnumber = str(int(number)//int(instruction[1:]))
        elif instruction[1] == '-':
            newnumber = ''.join([instruction[3] if d == instruction[0] else d for d in number])
        elif instruction == 'oct':
            newnumber = oct(int(number))[2:]
        elif instruction == 'bksp':
            newnumber = number[:-1]
            if not newnumber:
                newnumber = str(0)
        
        if len(newnumber)>4:
            continue

        if depth < 3:
            numbers3.add(newnumber)
            if depth < 2: # Do the next number regardless of if it's been found already; for part 1
                findnext(newnumber, depth+1)
        if newnumber not in numbers:
            numbers.add(newnumber)
            findnext(newnumber, depth+1)

numbers = set()
numbers3 = set()
findnext('0', 0)

ans1 = sum(map(int,numbers3))
ans2 = sum(map(int,numbers))

print('The answer to part 1: ', ans1)
print('The answer to part 2: ', ans2)