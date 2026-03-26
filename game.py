from board import *

class Game:
    def __init__(self):
        self.board = create_board()
        self.score = 0
        self.game_over = False

        spawn_tile(self.board)
        spawn_tile(self.board)

    def move(self, direction):
        if self.game_over:
            return

        if direction == 'left':
            new_board, moved, score = move_left(self.board)
        elif direction == 'right':
            new_board, moved, score = move_right(self.board)
        elif direction == 'up':
            new_board, moved, score = move_up(self.board)
        elif direction == 'down':
            new_board, moved, score = move_down(self.board)
        else:
            return

        if moved:
            self.board = new_board
            self.score += score 
            spawn_tile(self.board)

            if not can_move(self.board):
                self.game_over = True

    def print_board(self):
        for row in self.board:
            print(row)
        print("Score:", self.score)
        print()