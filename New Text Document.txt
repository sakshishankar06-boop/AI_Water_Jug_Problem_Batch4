from collections import deque

def water_jug_bfs(capacity1, capacity2, target):
    visited = set()
    queue = deque([((0, 0), [])])

    while queue:
        (jug1, jug2), path = queue.popleft()

        if (jug1, jug2) in visited:
            continue

        visited.add((jug1, jug2))
        path = path + [(jug1, jug2)]

        if jug1 == target or jug2 == target:
            return path

        states = [
            (capacity1, jug2),
            (jug1, capacity2),
            (0, jug2),
            (jug1, 0),
            (jug1 - min(jug1, capacity2 - jug2),
             jug2 + min(jug1, capacity2 - jug2)),
            (jug1 + min(jug2, capacity1 - jug1),
             jug2 - min(jug2, capacity1 - jug1))
        ]

        for state in states:
            if state not in visited:
                queue.append((state, path))

    return None


result = water_jug_bfs(4, 3, 2)

print("Water Jug Problem using BFS")
print("----------------------------")

if result:
    for step, state in enumerate(result):
        print(f"Step {step}: Jug 1 = {state[0]}L, Jug 2 = {state[1]}L")
else:
    print("Solution not possible")