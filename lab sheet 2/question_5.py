def calculate_block_heuristic(state, goal):
    """
    For each block that has the correct support structure, give +1 to every block in the support structure.
    For each block that has a wrong support structure: -1 to every block in the support structure.
    """
    # Assuming state and goal are dictionaries where key is block and value is what it sits on
    # 'Table' is the base.
    
    total_h = 0
    blocks = [b for b in goal.keys() if b != 'Table']
    
    for block in blocks:
        # Check support structure (the entire stack below it)
        is_correct = True
        curr = block
        while curr != 'Table':
            if state.get(curr) != goal.get(curr):
                is_correct = False
                break
            curr = goal.get(curr)
        
        # Calculate contribution: +1 or -1 for every block in the support structure
        # Support structure includes everything below 'block' down to the table.
        # Let's count the depth.
        depth = 0
        curr = block
        while state.get(curr) != 'Table' and state.get(curr) is not None:
            depth += 1
            curr = state.get(curr)
        
        contribution = (depth) * (1 if is_correct else -1)
        total_h += contribution
        print(f"Block {block}: Support Correct? {is_correct}, Depth below: {depth}, Contribution: {contribution}")

    return total_h

if __name__ == "__main__":
    # Example from PDF
    # Goal: D on C, C on B, B on A, A on Table
    goal = {'D': 'C', 'C': 'B', 'B': 'A', 'A': 'Table'}
    
    # Start: A on D, D on C, C on B, B on Table? Wait, let's look at image.
    # Page 2 shows: Start [A, D, C, B] (all on each other?), Goal [D, C, B, A]
    # Actually, the image shows Start: B on floor, C on B, D on C, A on floor. (Stack 1: B-C-D, Stack 2: A)
    # The example text says -6 for start and 6 for goal.
    
    start_state = {'D': 'C', 'C': 'B', 'B': 'Table', 'A': 'Table'}
    
    print("Calculating Heuristic for Goal State:")
    h_goal = calculate_block_heuristic(goal, goal)
    print(f"Total Heuristic for Goal: {h_goal}\n")

    print("Calculating Heuristic for Start State:")
    h_start = calculate_block_heuristic(start_state, goal)
    print(f"Total Heuristic for Start: {h_start}")
