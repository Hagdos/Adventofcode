import pyperclip
import sys
import os
sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), os.path.pardir, os.path.pardir)))
import Tiles
from collections import defaultdict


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

    def fill_damages(self): # Solution to part 1
        oldunknowns = {} 
        while len(oldunknowns) != len(self.unknowns): #This is a very slow way of rechecking. Reconfigure this to a stack; when a cell is updated add it's neighbours to the list again.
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

    def link_empty_tiles(self): # This finds the ends of each unclosed loop and makes a dict linking the open ends. 
        self.paths = dict()
        for r, row in enumerate(self.tiles):
            for c, character in enumerate(row):
                start = (r, c)
                if character == '.' and start not in self.paths and len(self.connections[start]) == 1:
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

                    self.paths[start] = nexttile
                    self.paths[nexttile] = start

    def fill_damages_single_loops(self): # Puts a block between links that have their ends directly next to eachother.
        for p1 in self.paths:
            p2 = self.paths[p1]
            if self.distance(p1, p2) == 1:
                self.blocks[p1].add((p2[0]-p1[0], p2[1]-p1[1]))
                self.blocks[p2].add((p1[0]-p2[0], p1[1]-p2[1]))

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
                    
    def __str__(self):
        string = ''

        size = self.get_size()
        for row in [100, 10, 1]:
            string += '\n    '
            for i in range(len(self.tiles[0])):
                string += f'{i//row%10}'
        string += '\n'

        for r, row in enumerate(self.tiles):
            string += f'{r:03d} '
            for char in row:
                if char == 'F':
                    string += '┌'
                elif char == '7':
                    string += '┐'
                elif char == 'J':
                    string += '┘'
                elif char == 'L':
                    string += '└'
                elif char == '-':
                    string += '━'

                else:
                    string += char
            string += '\n'
        return string            

file = open('2026/Day 9/input.txt').read()
ans1 = ans2 = 0

tiles = Pipes(file)

tiles.define_connections()
tiles.fill_damages()

ans1 = tiles.score()

tiles.link_empty_tiles()
while tiles.unknowns:
    tiles.fill_damages_single_loops()
    tiles.fill_damages()
    tiles.link_empty_tiles()

ans2 = tiles.score()

print(tiles)

print('The answer to part 1: ', ans1)
print('The answer to part 2: ', ans2)
pyperclip.copy(ans2)
