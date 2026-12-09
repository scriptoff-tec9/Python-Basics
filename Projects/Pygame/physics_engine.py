import sys
import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
FPS = 60
TITLE = "Pygame Boilerplate"
BG_COLOR = (30, 30, 30)
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
fps = 75
running = True
gravity = 1

pygame.display.set_caption(TITLE)
screen.fill(BG_COLOR)

def spawn_ball(pos):
    pygame.draw.circle(screen,(random.randint(1,255),random.randint(1,255),random.randint(1,255)),pos,10)



while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            spawn_ball(event.pos)
    
    pygame.display.flip()
    clock.tick(FPS)
pygame.quit()
sys.exit()
