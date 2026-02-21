def calculate_ttt_heuristic(board, player, opponent):
    """
    e(p) = (Open lines for player) - (Open lines for opponent)
    An open line is a row, column, or diagonal that does not contain any opponent's mark.
    """
    lines = []
    # Rows
    for r in range(3): lines.append(board[r])
    # Cols
    for c in range(3): lines.append([board[r][c] for r in range(3)])
    # Diagonals
    lines.append([board[i][i] for i in range(3)])
    lines.append([board[i][2-i] for i in range(3)])
    
    def count_open(p, opp):
        count = 0
        for line in lines:
            if opp not in line:
                count += 1
        return count

    player_open = count_open(player, opponent)
    opponent_open = count_open(opponent, player)
    
    return player_open - opponent_open

if __name__ == "__main__":
    # Example states
    board1 = [
        ['X', ' ', ' '],
        [' ', ' ', ' '],
        [' ', ' ', ' ']
    ]
    print("Board 1 (X at 0,0):")
    for row in board1: print(row)
    h1 = calculate_ttt_heuristic(board1, 'X', 'O')
    print(f"Heuristic e(p) for X: {h1}\n")

    board2 = [
        ['X', ' ', ' '],
        [' ', 'O', ' '],
        [' ', ' ', ' ']
    ]
    print("Board 2 (X at 0,0, O at 1,1):")
    for row in board2: print(row)
    h2 = calculate_ttt_heuristic(board2, 'X', 'O')
    print(f"Heuristic e(p) for X: {h2}")
