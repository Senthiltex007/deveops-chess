# Simple Console Chess Game
# Author: Practice Lab
# Only shows board, basic moves (for Git practice)

def create_board():
    board = [
        ["r","n","b","q","k","b","n","r"],
        ["p","p","p","p","p","p","p","p"],
        [" "," "," "," "," "," "," "," "],
        [" "," "," "," "," "," "," "," "],
        [" "," "," "," "," "," "," "," "],
        [" "," "," "," "," "," "," "," "],
        ["P","P","P","P","P","P","P","P"],
        ["R","N","B","Q","K","B","N","R"]
    ]
    return board

def print_board(board):
    print("  a b c d e f g h")
    for i,row in enumerate(board):
        print(8-i, end=" ")
        for piece in row:
            print(piece, end=" ")
        print(8-i)
    print("  a b c d e f g h\n")

def main():
    board = create_board()
    print_board(board)
    print("Simple Chess Board Initialized")
    print("Git commit practice only. No moves implemented.")

if __name__ == "__main__":
    main()

