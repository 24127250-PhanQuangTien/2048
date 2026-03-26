import random

#Tạo board
def create_board():
    return [[0]*4 for _ in range(4)]

#Spawn tile
def spawn_tile(board):
    empty = [(i, j) for i in range(4) for j in range(4) if board[i][j] == 0]
    if empty:
        i, j = random.choice(empty)
        board[i][j] = 2 if random.random() < 0.9 else 4

def move_row_left(row):
    new_row = [x for x in row if x != 0]
    score = 0

    i = 0
    while i < len(new_row) - 1:
        if new_row[i] == new_row[i+1]:
            new_row[i] *= 2
            score += new_row[i]   # 🔥 cộng điểm tại đây
            new_row.pop(i+1)
        i += 1

    return new_row + [0]*(4 - len(new_row)), score

def move_left(board):
    new_board = []
    moved = False
    total_score = 0

    for row in board:
        new_row, score = move_row_left(row)
        total_score += score

        if new_row != row:
            moved = True

        new_board.append(new_row)

    return new_board, moved, total_score

def reverse(board):
    return [row[::-1] for row in board]

def transpose(board):
    return [list(row) for row in zip(*board)]

def move_right(board):
    new_board, moved, score = move_left(reverse(board))
    return reverse(new_board), moved, score

def move_up(board):
    new_board, moved, score = move_left(transpose(board))
    return transpose(new_board), moved, score

def move_down(board):
    new_board, moved, score = move_right(transpose(board))
    return transpose(new_board), moved, score

def can_move(board):
    for i in range(4):
        for j in range(4):
            if board[i][j] == 0:
                return True
            if j < 3 and board[i][j] == board[i][j+1]:
                return True
            if i < 3 and board[i][j] == board[i+1][j]:
                return True
    return False