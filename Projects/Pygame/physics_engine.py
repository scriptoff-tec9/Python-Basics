
import sys
import pygame
import random
import math

pygame.init()

# Configuration
WIDTH, HEIGHT = 800, 600
FPS = 75
SUBSTEPS = 5
TITLE = "Physics Engine"
BG_COLOR = (30, 30, 30)
WHITE = (255, 255, 255)

GRAVITY = 980
RESTITUTION = 0.7

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
pygame.display.set_caption(TITLE)

# HUD typography
hud_font = pygame.font.SysFont("segoeui", 13)
hud_bold = pygame.font.SysFont("segoeui", 14, bold=True)

HUD_BG = (20, 22, 28)
HUD_BORDER = (55, 60, 70)
HUD_TEXT = (145, 153, 168)
HUD_ACCENT = (115, 190, 255)

running = True
balls = []


# Ball class
class Ball:
    def __init__(self, pos):
        self.name = f"ball{len(balls) + 1}"
        self.pos = pos
        self.color = (
            random.randint(1, 255),
            random.randint(1, 255),
            random.randint(1, 255)
        )
        self.radius = 10
        self.xvel = random.uniform(-100, 100)
        self.yvel = 0

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, self.pos, self.radius)


# Main loop
while running:

    dt = clock.tick(FPS) / 1000
    screen.fill(BG_COLOR)

    # 1. Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            balls.append(Ball(event.pos))

    # 2. Physics simulation
    sub_dt = dt / SUBSTEPS

    for _ in range(SUBSTEPS):

        # Ball movement and wall collisions
        for b in balls:
            b.yvel += GRAVITY * sub_dt

            new_x = b.pos[0] + b.xvel * sub_dt
            new_y = b.pos[1] + b.yvel * sub_dt

            # Left wall
            if new_x - b.radius <= 0:
                new_x = b.radius
                b.xvel = -b.xvel * RESTITUTION

            # Top wall
            if new_y - b.radius <= 0:
                new_y = b.radius
                b.yvel = -b.yvel * RESTITUTION

            # Right wall
            if new_x + b.radius >= WIDTH:
                new_x = WIDTH - b.radius
                b.xvel = -b.xvel * RESTITUTION

            # Bottom wall
            if new_y + b.radius >= HEIGHT:
                new_y = HEIGHT - b.radius
                b.yvel = -b.yvel * RESTITUTION

                if abs(b.yvel) <= GRAVITY * sub_dt:
                    b.yvel = 0

            b.pos = (new_x, new_y)

        # Ball-ball collisions
        for i in range(len(balls)):
            for j in range(i + 1, len(balls)):
                b1 = balls[i]
                b2 = balls[j]

                dx = b1.pos[0] - b2.pos[0]
                dy = b1.pos[1] - b2.pos[1]

                distance = math.sqrt(dx**2 + dy**2)

                if distance <= b1.radius + b2.radius and distance != 0:

                    overlap = b1.radius + b2.radius - distance

                    nx = dx / distance
                    ny = dy / distance

                    rvx = b1.xvel - b2.xvel
                    rvy = b1.yvel - b2.yvel

                    vel_along_normal = rvx * nx + rvy * ny

                    if vel_along_normal <= 0:
                        impulse = -(1 + RESTITUTION) * vel_along_normal
                        impulse /= 2

                        b1.xvel += impulse * nx
                        b1.yvel += impulse * ny

                        b2.xvel -= impulse * nx
                        b2.yvel -= impulse * ny

                    # Positional correction
                    b1.pos = (
                        b1.pos[0] + nx * overlap / 2,
                        b1.pos[1] + ny * overlap / 2
                    )

                    b2.pos = (
                        b2.pos[0] - nx * overlap / 2,
                        b2.pos[1] - ny * overlap / 2
                    )

    # 3. Rendering
    for b in balls:
        b.draw(screen)

    # 4. Minimal HUD
    fps = clock.get_fps()

    panel = pygame.Surface((190, 42), pygame.SRCALPHA)
    panel.fill((*HUD_BG, 225))

    screen.blit(panel, (12, 12))

    pygame.draw.rect(
        screen,
        HUD_BORDER,
        (12, 12, 190, 42),
        width=1,
        border_radius=7
    )

    # FPS
    screen.blit(
        hud_font.render("FPS", True, HUD_TEXT),
        (30, 22)
    )
    screen.blit(
        hud_bold.render(f"{fps:.0f}", True, HUD_ACCENT),
        (67, 22)
    )

    # Ball count
    screen.blit(
        hud_font.render("OBJECTS", True, HUD_TEXT),
        (110, 22)
    )
    screen.blit(
        hud_bold.render(str(len(balls)), True, (235, 238, 245)),
        (170, 22)
    )

    pygame.display.flip()


pygame.quit()
sys.exit()
