from z3 import *

file = open('2026/Day 7/input.txt').readlines()

instructions = [(x.strip().split()[0],x.strip().split()[2:]) for x in file]

Xc = Solver()
Yc = Solver()

for key, relation in instructions:
    k1 = Real(key)
    if relation[0] == 'at':
        x, y = (int(i) for i in relation[1].split(','))
        Xc.add(k1 == x)
        Yc.add(k1 == y)
    elif relation[1] == 'from':
        x, y = (int(i) for i in relation[0].split(','))
        k2 = Real(relation[2])
        Xc.add(k1 == k2 + x)
        Yc.add(k1 == k2 + y)
    elif relation[0] == 'between':
        k2 = Real(relation[1])
        k3 = Real(relation[3])
        Xc.add(2*k1 == k2 + k3)
        Yc.add(2*k1 == k2 + k3)
    else:
        assert False
        
shovel = Real('SHOVEL')
X = Real('X')

Xc.check()
Yc.check()

ans1 = f'{Xc.model().eval(shovel)},{Yc.model().eval(shovel)}'
ans2 = f'{Xc.model().eval(X)},{Yc.model().eval(X)}'

print(f'The answer to part 1: {ans1}')
print(f'The answer to part 2: {ans2}')