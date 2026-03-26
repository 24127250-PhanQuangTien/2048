import pygame
import sys
from game import Game
from ui import draw

pygame.init()

screen = pygame.display.set_mode((400, 500))
clock = pygame.time.Clock()

game = Game()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                game.move('left')
            elif event.key == pygame.K_d:
                game.move('right')
            elif event.key == pygame.K_w:
                game.move('up')
            elif event.key == pygame.K_s:
                game.move('down')

    screen.fill((187, 173, 160))
    pygame.draw.rect(screen, (143, 122, 102), (10, 10, 180, 50), border_radius=8)
    draw(screen, game.board, game.score)

    pygame.display.update()
    clock.tick(60)