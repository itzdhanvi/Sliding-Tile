import heapq

# Goal state
goal_state = [[1,2,3],
              [4,5,6],
              [7,8,0]]

# Find position of 0 (empty tile)
def find_zero(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

# Heuristic function (Manhattan Distance)
def heuristic(state):
    distance = 0
    for i in range(3):
        for j in range(3):
            value = state[i][j]
            if value != 0:
                goal_x = (value - 1) // 3
                goal_y = (value - 1) % 3
                distance += abs(i - goal_x) + abs(j - goal_y)
    return distance

# Generate possible moves
def get_neighbors(state):
    neighbors = []
    x, y = find_zero(state)

    moves = [(-1,0),(1,0),(0,-1),(0,1)]

    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_state = [row[:] for row in state]
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            neighbors.append(new_state)

    return neighbors

def state_to_tuple(state):
    return tuple(tuple(row) for row in state)

def a_star(start):
    pq = []
    heapq.heappush(pq, (heuristic(start), 0, start, []))

    visited = set()

    while pq:
        f, g, current, path = heapq.heappop(pq)

        if current == goal_state:
            return path + [current]

        visited.add(state_to_tuple(current))

        for neighbor in get_neighbors(current):
            if state_to_tuple(neighbor) not in visited:
                heapq.heappush(
                    pq,
                    (
                        g + 1 + heuristic(neighbor),
                        g + 1,
                        neighbor,
                        path + [current]
                    )
                )

    return None

# Initial state
start_state = [[1,2,3],
               [4,0,6],
               [7,5,8]]

solution = a_star(start_state)

# Print solution
if solution:
    for step in solution:
        for row in step:
            print(row)
        print()
else:
    print("No solution found")