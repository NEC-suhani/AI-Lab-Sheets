from collections import deque

class NPuzzle:
    def __init__(self, initial, goal):
        self.initial = tuple(tuple(row) for row in initial)
        self.goal = tuple(tuple(row) for row in goal)
        self.size = len(initial)

    def find_blank(self, state):
        for r in range(self.size):
            for c in range(self.size):
                if state[r][c] == 0:
                    return r, c

    def goalTest(self, state):
        return state == self.goal

    def successor(self, state):
        r, c = self.find_blank(state)
        moves = [(-1, 0, "Up"), (1, 0, "Down"), (0, -1, "Left"), (0, 1, "Right")]
        successors = []
        
        for dr, dc, move in moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.size and 0 <= nc < self.size:
                # Convert tuple to list for mutation
                new_state = [list(row) for row in state]
                new_state[r][c], new_state[nr][nc] = new_state[nr][nc], new_state[r][c]
                successors.append((tuple(tuple(row) for row in new_state), move))
        return successors

def generate_path(state, parent_map):
    path = []
    curr = state
    while curr is not None:
        path.append(curr)
        curr = parent_map.get(curr, (None, None))[0]
    return path[::-1]

def search(problem, method="BFS"):
    start = problem.initial
    if method == "BFS":
        frontier = deque([start])
    else:
        frontier = [start]
        
    closed_list = {start: (None, "Start")}
    
    while frontier:
        curr = frontier.popleft() if method == "BFS" else frontier.pop()
        
        if problem.goalTest(curr):
            return generate_path(curr, closed_list), closed_list
        
        for succ, move in problem.successor(curr):
            if succ not in closed_list:
                closed_list[succ] = (curr, move)
                frontier.append(succ)
    return None

if __name__ == "__main__":
    # 3x3 Puzzle (8-puzzle)
    initial = [[1, 2, 3], [4, 0, 5], [6, 7, 8]]
    goal = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
    
    puzzle = NPuzzle(initial, goal)
    print("Solving 8-puzzle using BFS...")
    path, info = search(puzzle, "BFS")
    
    if path:
        print(f"Found solution in {len(path)-1} moves.")
        for i, state in enumerate(path):
            move = info[state][1]
            print(f"Step {i}: {move}")
            for row in state: print(row)
            print()
    else:
        print("No solution found.")
