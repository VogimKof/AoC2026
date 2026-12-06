from collections import deque, defaultdict

with open("input.txt", "r") as f:
    lines = f.read().split()

    connections = defaultdict(list)

    for line in lines:
        end1, end2 = line.split("-")

        for end in end2.split(","):
            connections[end1].append(end)
            connections[end].append(end1)

    #find largest square borders (2 and 3 connections)
    q = deque()
    visited = set()

    for key, value in connections.items():
        if len(value) == 2 or len(value) == 3:
            q.append(key)
            visited.add(key)

    # we go through outer to inner square (the last one left is the center)
    while q:

        if len(q) == 1:
            print(q.popleft())
            break
        
        current = q.popleft()

        for neighbor in connections[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                q.append(neighbor)
    