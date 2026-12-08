import pyperclip

def calculateN(i, seed):
    # ABC-rule to calculate N. -(-x//2) to make sure it rounds up
    N = -(-(-1 + (1+8*(i-len(seed)))**0.5)//2)

    return int(N)

def findletter(position, seed):

    if position <= len(seed):
        return seed[position-1]

    N = calculateN(position, seed)
    wordlength = len(seed) + (N * (N+1))//2
    prevposition = N + wordlength-position

    return findletter(prevposition, seed)

seed = 'qsjdpkmv'
start = 1457
length = 16

seed = 'fhwibqnrenpaxxsrjwyw'
start = 12345
length = 9876

seed = 'hlhvpespkjxslujodejluygdijxpxcubdvfxkrdyybgrarhkvmlgopnesmhdrrpoocacnlicvdcrytvn'
start = 123456789
# length = 9876543

ans1 = ans2 = ''
for i in range(start, start+length):
    ans1 += findletter(i, seed)

start += 100000000000000
for i in range(start, start+length):
    ans2 += findletter(i, seed)

print('The answer to part 1: ', ans1)
print('The answer to part 2: ', ans2)