import sys
import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
FPS = 75
TITLE = "Physics Engine"
BG_COLOR = (30, 30, 30)
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
running = True
gravity = 2

pygame.display.set_caption(TITLE)
balls = []
class Ball:
    def __init__(self,pos):
        self.name = f"ball{len(balls)+1}"
        self.pos = pos
        self.color = (random.randint(1,255),random.randint(1,255),random.randint(1,255))
        self.radius = 10
        self.yvel = 0
    def draw(self,surface):
        pygame.draw.circle(surface,self.color,self.pos,self.radius)




while running:
    screen.fill(BG_COLOR)   
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            print("mouse down!")
            balls.append(Ball(event.pos))
    for b in balls:
        b.yvel += gravity
        new_y = b.pos[1] + b.yvel
        if new_y+b.radius>=HEIGHT:
            new_y = HEIGHT - b.radius
            b.yvel= -b.yvel * 0.7
            if abs(b.yvel) <= gravity:
                b.yvel = 0
        b.pos = (b.pos[0], new_y )
        b.draw(screen)
    pygame.display.flip()
    clock.tick(FPS)
pygame.quit()
sys.exit()
