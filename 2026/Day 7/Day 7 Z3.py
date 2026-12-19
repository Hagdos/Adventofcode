from z3 import *

file = open('2026/Day 7/test.txt').readlines()

instructions = {x.strip().split()[0]:x.strip().split()[2:] for x in file}

Xc = Solver()
Yc = Solver()

variables = dict()

for key, relation in instructions.items():
    if key not in variables:
        variables[key] = Real(key)

    if relation[0] == 'at':
        x, y = (int(i) for i in relation[1].split(','))
        Xc.add(variables[key] == x)
        Yc.add(variables[key] == y)
    elif relation[1] == 'from':
        x, y = (int(i) for i in relation[0].split(','))
        k2 = relation[2]
        if k2 not in variables:
            variables[k2] = Real(k2)
        Xc.add(variables[key] == variables[k2] + x)
        Yc.add(variables[key] == variables[k2] + y)
    elif relation[0] == 'between':
        k2 = relation[1]
        k3 = relation[3]
        if k2 not in variables:
            variables[k2] = Real(k2)
        if k3 not in variables:
            variables[k3] = Real(k3)
        Xc.add(2*variables[key] == variables[k2] + variables[k3])
        Yc.add(variables[key] == (variables[k2] + variables[k3])/2)
    else:
        assert False
        
shovel = Real('SHOVEL')
X = Real('X')

print(Xc.check())
print(Yc.check())
print(Xc.model())

ans1 = f'{Xc.model().eval(shovel)},{Yc.model().eval(shovel)}'
ans2 = f'{Xc.model().eval(X)},{Yc.model().eval(X)}'

print(f'The answer to part 1: {ans1}')
print(f'The answer to part 2: {ans2}')