# Graph representation using adjacency list
graph = {
    1: [2, 3, 4],
    2: [5, 6],
    3: [],
    4: [7, 8],
    5: [9, 10],
    6: [],
    7: [11, 12],
    8: [],
    9: [],
    10: [],
    11: [],
    12: []
}

visited = []   # List to keep track of visited nodes
queue = []     # Queue for BFS


def bfs(start_node):
    visited.append(start_node)
    queue.append(start_node)

    while queue:
        node = queue.pop(0)  # FIFO
        print(node, end=" ")

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)


print("Following is the Breadth-First Search:")
bfs(1)
