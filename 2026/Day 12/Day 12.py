import pyperclip
import sys
import os
sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), os.path.pardir, os.path.pardir)))
import Tiles
import heapq as hq

def map_mundane(mundanerooms):
    # Transform the mundane-rooms to distance-maps from each input
    entrances = {(size//2, 0), (size//2, size-1), (0, size//2), (size-1, size//2)}

    for room in mundanerooms.keys():
        directiondict = {}
        for e1 in entrances:
            directiondict[e1] = {}
            scores = mundanerooms[room].Dijkstra(e1)
            for e2 in entrances:
                if e1 != e2:
                    if e2 in scores:
                        directiondict[e1][e2] = scores[e2]
            if not directiondict[e1]:
                directiondict.pop(e1) # Remove the dead-end entrances
                
        mundanerooms[room] = directiondict

    return mundanerooms

def map_recursive(depth):
    lowersize = size**depth
    entrances = {entrance for p in range(size) for entrance in ((p, 0), (p, size-1), (0, p), (size-1, p))}

    connections = {}
    for room in recursiverooms.keys():
        connections[room] = {}
        for e1 in entrances:
            entrance_room = recursiverooms[room][e1[0]][e1[1]]
            for e2 in roomlinks[depth-1][entrance_room]:
                for d in (0, 1):

                    if (e1[d] == e2[d] and e1[d] == 0 or 
                        e1[d] == size-1 and e2[d] == lowersize-1): 

                        entrance = combine(e1, e2, lowersize)
                        c = Dijkstra(room, entrance, depth)
                        if c:
                            connections[room][entrance] = c

    return connections

def Dijkstra(room, start, depth):
    Queue = []
    hq.heappush(Queue, (0, start))
    scores = {}

    while Queue:
        (currentScore, position) = hq.heappop(Queue)

        #TODO maybe put this back before putting things on the queue?
        if position not in scores or currentScore < scores[position]:  
            scores[position] = currentScore

            # Check all neighbours:
            for neighbour, distance in findneighbours(room, position, depth):
                if in_range(neighbour, depth):
                        hq.heappush(Queue, (currentScore + distance, neighbour))

    # Return only the connections that are on the edges
    edges = {}
    for location in scores:
        for d in (0, 1):
            if location[d] in (0, size**(depth+1)-1):
                edges[location] = scores[location]
    edges.pop(start)
    return edges

def findneighbours(room, location, depth):
    lowersize = size**depth
    upper = tuple(location[d]//(lowersize) for d in (0,1))
    lower = tuple(location[d]%(lowersize) for d in (0,1))

    # Room name of the square we're currently in on the upper level
    lower_room = recursiverooms[room][upper[0]][upper[1]] 

    for neighbour, distance in roomlinks[depth-1][lower_room].get(lower, {}).items(): 
        new_neighbour = combine(upper, neighbour, lowersize)
        yield (new_neighbour, distance)

    for dim in (0, 1):
        
        if lower[dim] == 0: # On the left or top edge
            newupper = tuple(upper[d] - 1 if d == dim else upper[d] for d in (0, 1))
            newlower = tuple(lowersize-1 if d == dim else lower[d] for d in (0, 1))
            yield (combine(newupper, newlower, lowersize), 1)

        elif lower[dim] == lowersize-1: # On the right or lower edge
            newupper = tuple(upper[d] + 1 if d == dim else upper[d] for d in (0, 1))
            newlower = tuple(0 if d == dim else lower[d] for d in (0, 1))
            yield (combine(newupper, newlower, lowersize), 1)

def combine(upper, lower, lowersize):
    return tuple(upper[d]*lowersize+lower[d] for d in (0, 1))

def in_range(location, depth):
    if all(0 <= location[d] < size**(depth+1) for d in (0,1)):
        return True
    return False

file = open('2026/Day 12/input.txt').read()

data = file.split('\n\n')
ans1 = ans2 = 0

mundanerooms = {}
recursiverooms = {}
# Depth 0 is the mundanerooms layout. Depth 1-9 are the recursive versions.
roomlinks = []

for line in data: # Read the input into two dicts
    if 'Room' in line:
        line = line.split('\"')
        roomname = line[1]
    elif '#' in line:
        mundanerooms[roomname] = Tiles.Tiles(line)
    else:
        recursiverooms[roomname] = line.split()

size = len(mundanerooms['T'].tiles)

roomlinks.append(map_mundane(mundanerooms))

for depth in range(1, 10):
    roomlinks.append(map_recursive(depth))

print(f"The answer to part 1 is: {list(list(roomlinks[9]['T'].values())[0].values())[0]}")