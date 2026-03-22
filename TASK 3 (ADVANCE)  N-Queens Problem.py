def print_board(board):
    """Print the chessboard in a readable format."""
    for row in board:
        print(" ".join(row))
    print("\n")


def is_safe(board, row, col, n):
    """Check if placing queen at (row, col) is safe."""

    # Check column
    for i in range(row):
        if board[i][col] == "Q":
            return False

    # Check upper-left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == "Q":
            return False
        i -= 1
        j -= 1

    # Check upper-right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == "Q":
            return False
        i -= 1
        j += 1

    return True


def solve_n_queens(board, row, n):
    """Backtracking function to solve N-Queens."""

    # Base case: All queens placed
    if row == n:
        print("One possible solution:\n")
        print_board(board)
        return True  # Change to False if you want all solutions

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = "Q"  # Place queen

            if solve_n_queens(board, row + 1, n):
                return True

            board[row][col] = "."  # Backtrack

    return False


def main():
    n = int(input("Enter value of N: "))

    # Create empty board
    board = [["." for _ in range(n)] for _ in range(n)]

    if not solve_n_queens(board, 0, n):
        print("No solution exists.")


if __name__ == "__main__":
    main()
5
