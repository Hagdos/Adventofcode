import pyperclip
import pyperclip
import sys
import os
sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), os.path.pardir, os.path.pardir)))
import Tiles
from collections import defaultdict
import heapq as hq

class Tiles(Tiles.Tiles):
    def __init__(self, data=None, size=[10, 10]):
        super().__init__(data, size)
        self.find_robots()

    def find_robots(self):
        self.robots = []
        self.shelters = []
        for r, row in enumerate(self.tiles):
            for c, char in enumerate(row):
                if char == '@':
                    self.robots.append((r,c))
                    self.set_tile((r,c), '.')
                if char == 'S':
                    self.shelters.append((r,c))
                    self.set_tile((r,c), '.')

        return self.robots, self.shelters

    def BFS(self, start, end):
        Queue = []
        hq.heappush(Queue, (0, start))  # Score, position
        distance2shelter = {}

        while Queue:
            (currentScore, position) = hq.heappop(Queue)

            if position in distance2shelter:
                continue

            distance2shelter[position] = currentScore

            # Check all neighbours:
            for n in self.neighbours(position):
                if self.get_tile(n) == '.':
                    hq.heappush(Queue, (currentScore + 1, n))

        self.distance2shelter.update(distance2shelter)
        return distance2shelter[end]

    def BFS2shelterparallel(self): # Is actually A* by now
        Queue = [] 
        hq.heappush(Queue, (0, 0, tuple(self.robots)))  # Score, position
        seen = dict()

        starting_locations = self.robots.copy()
        end_locations = set(self.shelters)
        
        while Queue:
            (_, currentScore, robots) = hq.heappop(Queue)

            if all(r in end_locations for r in robots):
                return currentScore

            # Check all 4 moves:
            for d in self.directions:
                newrobots = tuple(self.step(r, d) if self.get_tile(self.step(r, d)) == '.' else r for r in robots)
                if newrobots not in seen or currentScore + 1 < seen[newrobots]:
                    seen[newrobots] = currentScore + 1
                    sortingscore = ((currentScore + 1) + 
                                    max(self.distance2shelter[newrobots[i]] 
                                        for i in range(len(self.shelters))))
                    hq.heappush(Queue, (sortingscore, currentScore + 1, newrobots))

        assert False

    def part1(self):
        ans1 = 0
        self.distance2shelter = {}
        for r, s in zip(self.robots, self.shelters):
            ans1 += self.BFS(s, r) # Do pathfinding from shelter to robot; so we have a map of distances towards the shelter.
        return ans1
        
ans1 = ans2 = 1
maps = open('2026/Day 10/input.txt').read().split('\n\n')
for m in maps[:]:
    tiles = Tiles(m)
    print(tiles)
    ans1 *= tiles.part1()

    a2 = tiles.BFS2shelterparallel()
    ans2 *= a2
    print(a2)

print('The answer to part 1: ', ans1)
print('The answer to part 2: ', ans2)

pyperclip.copy(ans2)

