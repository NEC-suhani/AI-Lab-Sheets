class HillClimbingEightPuzzle:
    def __init__(self, initial, goal):
        self.initial = tuple(tuple(row) for row in initial)
        self.goal = tuple(tuple(row) for row in goal)
        self.size = 3

    def heuristic(self, state):
        # Misplaced tiles (as h, we want to minimize this)
        count = 0
        for r in range(self.size):
            for c in range(self.size):
                if state[r][c] != 0 and state[r][c] != self.goal[r][c]:
                    count += 1
        return count

    def get_successors(self, state):
        r, c = None, None
        for i in range(self.size):
            for j in range(self.size):
                if state[i][j] == 0:
                    r, c = i, j
                    break
        
        successors = []
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.size and 0 <= nc < self.size:
                new_state = [list(row) for row in state]
                new_state[r][c], new_state[nr][nc] = new_state[nr][nc], new_state[r][c]
                successors.append(tuple(tuple(row) for row in new_state))
        return successors

def steepest_ascent_hill_climbing(problem):
    current = problem.initial
    print("Initial Heuristic:", problem.heuristic(current))
    
    while True:
        neighbors = problem.get_successors(current)
        if not neighbors:
            break
            
        next_node = min(neighbors, key=lambda s: problem.heuristic(s))
        
        if problem.heuristic(next_node) >= problem.heuristic(current):
            # No better neighbor found
            break
        
        current = next_node
        print("Current Heuristic:", problem.heuristic(current))
        if problem.heuristic(current) == 0:
            return current
            
    return current

if __name__ == "__main__":
    initial = [[1, 2, 3], [4, 0, 5], [7, 8, 6]]
    goal = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
    
    puzzle = HillClimbingEightPuzzle(initial, goal)
    print("Running Hill Climbing...")
    result = steepest_ascent_hill_climbing(puzzle)
    
    print("\nResulting State:")
    for row in result: print(row)
    if puzzle.heuristic(result) == 0:
        print("Success!")
    else:
        print("Stuck at local optima.")
