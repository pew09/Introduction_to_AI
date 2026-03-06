import heapq

def astar(graph, start, goal, heuristic):
    open_list = []
    heapq.heappush(open_list, (0, start))

    g_cost = {start: 0}
    parent = {start: None}

    while open_list:
        current = heapq.heappop(open_list)[1]

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return path[::-1]

        for neighbor, cost in graph[current]:
            new_cost = g_cost[current] + cost

            if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                g_cost[neighbor] = new_cost
                priority = new_cost + heuristic[neighbor]
                heapq.heappush(open_list, (priority, neighbor))
                parent[neighbor] = current

    return None


graph = {
    'S': [('A',2),('B',4)],
    'A': [('C',3)],
    'B': [('C',1)],
    'C': [('G',2)],
    'G': []
}

heuristic = {
    'S':7,'A':5,'B':3,'C':2,'G':0
}

path = astar(graph,'S','G',heuristic)
print("Shortest Path:", path)