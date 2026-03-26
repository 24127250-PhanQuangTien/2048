import pygame

pygame.font.init()
FONT = pygame.font.SysFont("arial", 40, bold=True)
SCORE_FONT = pygame.font.SysFont("arial", 30, bold=True)

COLORS = {
    0: (205, 193, 180),
    2: (238, 228, 218),
    4: (237, 224, 200),
    8: (242, 177, 121),
    16: (245, 149, 99),
    32: (246, 124, 95),
    64: (246, 94, 59),
}

CELL_SIZE = 100
PADDING = 10

def draw(screen, board, score):
    score_text = SCORE_FONT.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    for i in range(4):
        for j in range(4):
            value = board[i][j]
            color = COLORS.get(value, (60, 58, 50))

            x = j * CELL_SIZE + PADDING
            y = i * CELL_SIZE + PADDING + 80    

            rect = pygame.Rect(
                x, y,
                CELL_SIZE - PADDING,
                CELL_SIZE - PADDING
            )

            pygame.draw.rect(
                screen,
                color,
                rect,
                border_radius=8
            )

            if value != 0:
                text = FONT.render(str(value), True, (0, 0, 0))
                text_rect = text.get_rect(center=rect.center)
                screen.blit(text, text_rect)