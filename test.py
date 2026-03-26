from board import move_left

board = [
    [2, 4, 8, 16],
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]

new_board, moved = move_left(board)
print(moved)  
