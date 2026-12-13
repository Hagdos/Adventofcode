import pyperclip
import sys
import os
sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), os.path.pardir, os.path.pardir)))
import Tiles
from collections import defaultdict
import heapq as hq

class Pipes(Tiles.Tiles):
    def __init__(self, data=None, size=[10, 10]):
        super().__init__(data, size)

        self.links = {'F': {(1, 0), (0, 1)},
                    'J': {(-1, 0), (0, -1)}, 
                    '7': {(1, 0), (0, -1)},
                    'L': {(-1, 0), (0, 1)},
                    '#': {},
                    '|': {(-1, 0), (1, 0)},
                    '-': {(0, 1), (0, -1)},}

        self.nolinks = {c:{d for d in self.directions if d not in self.links[c]} for c in self.links}
        self.unknowns = set()
        self.connections = defaultdict(set)
        self.blocks = defaultdict(set)

    def walls(self, pos):
        for d in self.directions:
            step = self.step(pos, d)
            if not self.in_range(step):
                yield d

    def set_tile(self, location, char):
        self.tiles[location[0]][location[1]] = char
        self.create_links(location, char)

    # Make 2 dictionaries with connections and blocks for each tile. What tile do they connect with or are blocked by?
    def define_connections(self):
        for r, row in enumerate(self.tiles):
            for c, character in enumerate(row):
                location = (r,c)
                if character in ['F', 'J', '7', 'L', '#', '|', '-']:
                    self.create_links(location, character)
                else:
                    self.unknowns.add(location)

                for n in self.walls(location): 
                    self.blocks[location].add(n)

    def create_links(self, location, character):
        link_neighbours = self.links[character]
        block_neighbours = self.nolinks[character]

        for step in link_neighbours:
            n = self.step(location, step)
            assert self.in_range(n)
            self.connections[location].add(step)
            self.connections[n].add(tuple(-i for i in step))
        for step in block_neighbours:
            n = self.step(location, step)
            if self.in_range(n):
                self.blocks[location].add(step)
                self.blocks[n].add(tuple(-i for i in step))

    def fill_damages(self):
        oldunknowns = {}
        while len(oldunknowns) != len(self.unknowns):
            oldunknowns = self.unknowns.copy()

            for location in oldunknowns:
                if len(self.blocks[location]) == 2: # This must be a connection between the other two neighbours
                    for c, s in self.nolinks.items():
                        if self.blocks[location] == s:
                            self.set_tile(location, c)
                            self.unknowns.remove(location)
                            break
                elif len(self.connections[location]) == 2:
                    for c, s in self.links.items():
                        if self.connections[location] == s:
                            self.set_tile(location, c)
                            self.unknowns.remove(location)
                            break
                    # This must be a connection between the connecting blocks
        return None 

    def link_empty_tiles(self):
        self.links = dict()
        for r, row in enumerate(self.tiles):
            for c, character in enumerate(row):
                start = (r, c)
                if character == '.' and start not in self.links and len(self.connections[start]) == 1:
                    s, = self.connections[start]
                    nexttile = self.step(start, s)
                    path = {start, nexttile}
                    while len(self.connections[nexttile]) == 2:
                        for d in self.connections[nexttile]:
                            n = self.step(nexttile, d) 
                            if n not in path:
                                nexttile = n
                                path.add(nexttile)
                                break

                    self.links[start] = nexttile
                    self.links[nexttile] = start

    def find_path(self):
        start = next(iter(self.links))
        path = set()

        return self.recursive_pathfind(start, start, path)

    def recursive_pathfind(self, node, start, path):
        if node == start and path:
            return path

        longestpath = {}
        for d in self.directions:
            if d not in self.connections[node] and d not in self.blocks[node]:
                n = self.step(node, d)
                if n not in path:
                    newpath = path.copy()
                    newpath.add(n)
                    if n in self.links:
                        n2 = self.links[n]
                        newpath.add(n2)
                        newpath = self.recursive_pathfind(n2, start, newpath)
                    else:
                        newpath = self.recursive_pathfind(n, start, newpath)
                    if len(newpath) > len(longestpath):
                        longestpath = newpath
        return longestpath





            
    def fill_all_damages(self, start): # This is extremely slow; but it works...
        # BFS, keeping track of the path taken, prioritizing the longest path.
        
        for d in self.directions: # Find a first step
            if d not in self.blocks[start]:
                n = self.step(start, d)
        Queue = []
        path = [start, n]
        found = set(n)
        
        hq.heappush(Queue, (2, found, path, n))

        while Queue:
            pathlength, found, path, position = hq.heappop(Queue)

            if position == start:
                if pathlength == 99: # N^2+1 (2x start) - number of blockades
                    return path
                    continue

            for d in self.directions:
                if d not in self.blocks[position]:
                    n = self.step(position, d)
                    if n not in found:
                        newfound = found.copy()
                        newfound.add(n)
                        hq.heappush(Queue, (pathlength + 1, newfound, path+[n], n))

        # return longestpath

    def score(self):
        printtimes = {'|': 2,
                      '-': 3,
                      'F': 5,
                      '7': 7,
                      'L': 11,
                      'J': 13}
        score = 0
        for r, row in enumerate(self.tiles):
            for c, column in enumerate(row):
                location = (r,c)
                character = self.get_tile(location)
                if character in ['F', 'J', '7', 'L', '|', '-']: 
                    score += printtimes[character] * (1+r+1000*c)
        return score

    def debug(self):
        s = 0
        for link in self.links:
            if self.distance(link, self.links[link]) == 1:
                s += 1
        return s//2
                    
                

file = open('2026/Day 9/input.txt').read()
ans1 = ans2 = 0

tiles = Pipes(file)
# tiles.print_Tiles()

tiles.define_connections()
tiles.fill_damages()

print(tiles)

ans1 = tiles.score()

tiles.link_empty_tiles()
ans2 = tiles.debug()
# ans2 = len(tiles.find_path())

print('The answer to part 1: ', ans1)
print('The answer to part 2: ', ans2)
pyperclip.copy(ans1)

# Still takes far too long.
# New idea: Start from the links. Add "links" for the dots that don't have a link; they will link to themselves.
# Every link can connect to two other links; one left and one right.  How do you make a loop that incorporates all links?
# 
# Good idea: First add in more letters; by checking for simple loops. There are quite a lot of those. 
# There are 334 links that have a distance of one; out of 1584 possible links. Add a block between these links.