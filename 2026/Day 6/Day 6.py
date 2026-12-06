import pyperclip
import heapq as hq

def BFS(start):
    q = []
    hq.heappush(q, (0, start))
    seen = set()
    distances = {start: 0}

    while q:
        (score, node) = hq.heappop(q)

        if node in seen:
            continue

        seen.add(node)
        distances[node] = score

        for n in links[node]:
            hq.heappush(q, (score+1, n))

    return distances

def distance(x1, y1, x2, y2):
    return abs(x1-x2)+abs(y1-y2)

file = open('2026/Day 6/input.txt').readlines()

links = {int(i): {int(n) for n in j.split(',')} for i, j in [x.strip().split('-') for x in file]}

for node in links.copy():
    for v in links[node]:
        try:
            links[v].add(node)
        except KeyError:
            links[v] = {node}
ans1 = ans2 = 0

cornerdistances = []
cornernodes = []
for node in links:
    if len(links[node])==2: #It's a corner 
        cornernodes.append(node)
        cornerdistances.append(BFS(node))

for node in links:
    if cornerdistances[0][node] == cornerdistances[1][node] == cornerdistances[2][node]: # The middle node has the same distance to each corner. Three corners is enough to find the middle node.
        ans1 = node
        break

## Part 2 ##

def triangulate(node, knownlocations): # This only works for node 1, 2, 3 right now (hard-coded coordinates)
    distances = {}
    for known_node in knownlocations:
        distances[known_node] = BFS(known_node)[node]

    options = set()

    x1, y1 = knownlocations[1]


    for x in range(100):
        y = y1 + distances[1]-abs(x-x1)
        # assert distance(x4, y4, 47, 30) == d1

        if all([distance(knownlocations[n][0], knownlocations[n][1], x, y) == distances[n] for n in knownlocations]):
            options.add((x, y))

        # Other option for y
        y = y1 - (distances[1]-abs(x-x1))

        if all([distance(knownlocations[n][0], knownlocations[n][1], x, y) == distances[n] for n in knownlocations]):
            options.add((x, y))

    return options

knownlocations = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

for corner in cornernodes:
    c = BFS(corner) # This could be cleaned up; because it's already calculated in cornerdistances.
    if any(c[2026] == c[n]+BFS(n)[2026] for n in [1,2,3]):
        continue # If any known point is between the corner and the goal; it doesn´t add information

    loc = triangulate(corner, knownlocations).pop() 
    # Pick a random valid position for the corner. It seems to not matter for my input; but not universally true.
    # A more generic function would find the distance to the walls first to find the exact corner location.
    knownlocations[corner] = loc
    break

ans2 = triangulate(2026, knownlocations)

print('The answer to part 1: ', ans1)
print('The answer to part 2: ', ans2)
pyperclip.copy(ans1)


