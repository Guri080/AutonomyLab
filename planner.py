import numpy as np
import heapq
import heapq

def get_neighbors(spacing,node, nodes):
    neighbors = []

    directions = [
        (spacing, 0),
        (-spacing, 0),
        (0, spacing),
        (0, -spacing)
    ]

    for point in directions:
        diff = tuple(a + b for a, b in zip(node, point))
        if diff in nodes:
            neighbors.append(diff)

    return neighbors


def heuristic(node, goal):
    return abs(node[0] - goal[0]) + abs(node[1] - goal[1])


def astar(start, goal, nodes, spacing):
    if start not in nodes or goal not in nodes:
        return None

    heap = [(heuristic(start, goal), start)]
    g_score = {start: 0}
    parent = {}

    while heap:
        f, current = heapq.heappop(heap)

        # skip outdated heap entries
        if f > g_score[current] + heuristic(current, goal):
            continue

        # reconstruct path
        if current == goal:
            path = [current]

            while current != start:
                current = parent[current]
                path.append(current)

            return path[::-1]

        # explore neighbors
        for neighbor in get_neighbors(spacing, current, nodes):

            tentative_g = g_score[current] + spacing

            if tentative_g < g_score.get(neighbor, float('inf')):

                g_score[neighbor] = tentative_g
                parent[neighbor] = current

                h = heuristic(neighbor, goal)
                f = tentative_g + h

                heapq.heappush(heap, (f, neighbor))

    return None