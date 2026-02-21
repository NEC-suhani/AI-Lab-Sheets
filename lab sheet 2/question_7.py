import heapq

class EightPuzzleAStar:
    def __init__(self, initial, goal):
        self.initial = tuple(tuple(row) for row in initial)
        self.goal = tuple(tuple(row) for row in goal)
        self.size = 3

    def find_blank(self, state):
        for r in range(self.size):
            for c in range(self.size):
                if state[r][c] == 0: return r, c

    def heuristic(self, state):
        # Manhattan Distance
        dist = 0
        for r in range(self.size):
            for c in range(self.size):
                val = state[r][c]
                if val != 0:
                    # Find where val should be in goal
                    target_r, target_c = None, None
                    for gr in range(self.size):
                        for gc in range(self.size):
                            if self.goal[gr][gc] == val:
                                target_r, target_c = gr, gc
                                break
                    dist += abs(r - target_r) + abs(c - target_c)
        return dist

    def successor(self, state):
        r, c = self.find_blank(state)
        successors = []
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.size and 0 <= nc < self.size:
                new_state = [list(row) for row in state]
                new_state[r][c], new_state[nr][nc] = new_state[nr][nc], new_state[r][c]
                successors.append(tuple(tuple(row) for row in new_state))
        return successors

def a_star(problem):
    start = problem.initial
    # (priority, cost, state, parent)
    frontier = []
    heapq.heappush(frontier, (problem.heuristic(start), 0, start, None))
    came_from = {}
    cost_so_far = {start: 0}

    while frontier:
        _, current_cost, current_state, _ = heapq.heappop(frontier)

        if current_state == problem.goal:
            path = []
            while current_state:
                path.append(current_state)
                current_state = came_from.get(current_state)
            return path[::-1]

        for next_state in problem.successor(current_state):
            new_cost = current_cost + 1
            if next_state not in cost_so_far or new_cost < cost_so_far[next_state]:
                cost_so_far[next_state] = new_cost
                priority = new_cost + problem.heuristic(next_state)
                heapq.heappush(frontier, (priority, new_cost, next_state, current_state))
                came_from[next_state] = current_state
    return None

if __name__ == "__main__":
    initial = [[1, 2, 3], [0, 4, 6], [7, 5, 8]]
    goal = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
    
    puzzle = EightPuzzleAStar(initial, goal)
    print("Solving 8-puzzle using A*...")
    path = a_star(puzzle)
    
    if path:
        print(f"Solution found in {len(path)-1} steps.")
        for i, s in enumerate(path):
            print(f"Step {i}:")
            for row in s: print(row)
    else:
        print("No solution found.")
