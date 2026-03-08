# Graph representation
graph = {
 'A':['B','C'],
 'B':['D','E'],
 'C':['F'],
 'D':['G','H'],
 'E':[],
 'F':['I','K'],
 'G':[],
 'H':['L'],
 'I':[],
 'K':['M'],
 'L':[],
 'M':[]
}

# BFS without queue
def bfs(start, goal):

    visited = []
    nodes = [start]

    while nodes:

        current = nodes.pop(0)

        if current not in visited:
            print(current)
            visited.append(current)

        if current == goal:
            print("Goal found")
            return

        for child in graph[current]:
            if child not in visited:
                nodes.append(child)

    print("Goal not found")


start = 'A'
goal = input("Enter goal state: ")

bfs(start, goal)