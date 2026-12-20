board = ["1", "2", "3","4", "5", "6","7", "8", "9"]

players = {"X" : "Player - 1",
           "Y" : "Player - 2"}

winning_combinations = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6)
)

occupied = set()

def show_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()
    
current_player = "X"

while True:
    show_board()
    try:
        position = int(input(f"ENTER THE POSITION FOR PLAYER-{current_player} : "))
    except ValueError:
        print("PLAESE ENTER THE VALID NUMBER")
        continue
    
    if position < 1 or position > 9:
        print(f"{10*"-"} PLEASE ENTER A VALID NUMBER BETWEEN 1-9 {10*"-"}")
        
    index = position - 1
    
    if index in occupied:
        print("THIS PLACE IS ALREADY FILL PLAESE SELECT OTHER PLACE")
    
    board[index] = current_player
    occupied.add(index)
    
    if any(board[a] == board[b] == board[c]
           for a,b,c in winning_combinations):
        show_board()
        print(f"players-{current_player} wins!")
        break
    
    if len(occupied) == 9:
        show_board()
        print("It's a draw!")
        break
    
    current_player = "O" if current_player == "X" else "X"