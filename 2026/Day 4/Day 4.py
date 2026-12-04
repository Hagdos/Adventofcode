import pyperclip

file = open('2026/Day 4/input.txt').readlines()

data = [x.strip() for x in file]
def find_fewest_instructions(line):

    for i in range(1, len(line)+1):
        valid = True
        instructions = ['?']*i
        for j in range(len(line)):
            if line[j] != '?':
                if instructions[j%i] == '?':
                    instructions[j%i] = line[j]
                elif instructions[j%i] != line[j]:
                    valid = False
                    break
        if valid:
            return(i)
    assert False
    return None

print('The answer to part 1: ', sum(map(find_fewest_instructions, data)))
print('The answer to part 2: ', find_fewest_instructions(''.join(data)))