from collections import deque

class WaterJug:
    def __init__(self, cap1, cap2, goal):
        self.cap1 = cap1
        self.cap2 = cap2
        self.goal = goal

    def goalTest(self, state):
        return state[0] == self.goal or state[1] == self.goal

    def successor(self, state):
        j1, j2 = state
        successors = []
        
        # Production Rules
        # 1. Fill J1
        successors.append(((self.cap1, j2), "Fill Jug 1"))
        # 2. Fill J2
        successors.append(((j1, self.cap2), "Fill Jug 2"))
        # 3. Empty J1
        successors.append(((0, j2), "Empty Jug 1"))
        # 4. Empty J2
        successors.append(((j1, 0), "Empty Jug 2"))
        # 5. Pour J1 -> J2
        pour_j1_j2 = min(j1, self.cap2 - j2)
        successors.append(((j1 - pour_j1_j2, j2 + pour_j1_j2), "Pour Jug 1 to Jug 2"))
        # 6. Pour J2 -> J1
        pour_j2_j1 = min(j2, self.cap1 - j1)
        successors.append(((j1 + pour_j2_j1, j2 - pour_j2_j1), "Pour Jug 2 to Jug 1"))
        
        return successors

def generate_path(state, parent_map):
    path = []
    curr = state
    while curr is not None:
        path.append(curr)
        curr = parent_map.get(curr, (None, None))[0]
    return path[::-1]

def bfs_search(jug_obj, initial_state):
    queue = deque([initial_state])
    closed_list = {initial_state: (None, "Initial State")}
    
    while queue:
        curr_state = queue.popleft()
        if jug_obj.goalTest(curr_state):
            return generate_path(curr_state, closed_list), closed_list

        for next_state, action in jug_obj.successor(curr_state):
            if next_state not in closed_list:
                closed_list[next_state] = (curr_state, action)
                queue.append(next_state)
    return None

def dfs_search(jug_obj, initial_state):
    stack = [initial_state]
    closed_list = {initial_state: (None, "Initial State")}
    
    while stack:
        curr_state = stack.pop()
        if jug_obj.goalTest(curr_state):
            return generate_path(curr_state, closed_list), closed_list

        for next_state, action in jug_obj.successor(curr_state):
            if next_state not in closed_list:
                closed_list[next_state] = (curr_state, action)
                stack.append(next_state)
    return None

if __name__ == "__main__":
    jug = WaterJug(4, 3, 2)
    start = (0, 0)
    
    print("Solving Water Jug Problem (4L, 3L) to get 2L using BFS:")
    path, info = bfs_search(jug, start)
    if path:
        for i, state in enumerate(path):
            action = info[state][1]
            print(f"Step {i}: {action} -> State {state}")
    else:
        print("No solution found.")

    print("\nSolving using DFS:")
    path_dfs, info_dfs = dfs_search(jug, start)
    if path_dfs:
         for i, state in enumerate(path_dfs):
            action = info_dfs[state][1]
            print(f"Step {i}: {action} -> State {state}")
