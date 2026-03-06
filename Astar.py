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
    'A': [('B',1),('C',3)],
    'B': [('D',1),('E',5)],
    'C': [('F',2)],
    'D': [('G',3)],
    'E': [('G',1)],
    'F': [('G',2)],
    'G': []
}

heuristic = {
    'A':7,'B':6,'C':4,'D':3,'E':1,'F':2,'G':0
}

path = astar(graph,'A','G',heuristic)
print("Shortest Path:", path)