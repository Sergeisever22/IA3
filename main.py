
import pygame
import bird

from settings import (
    WIDTH,
    HEIGHT,
    NUM_BIRDS,
    BACKGROUND,
    TEXT_COLOR
)

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Boids Simulation - Bird Flock")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 20)

birds = [bird.Bird() for _ in range(NUM_BIRDS)]

simulation_steps = 0

paused = False
running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # Пауза
            if event.key == pygame.K_SPACE:
                paused = not paused

            elif event.key == pygame.K_UP:
                bird.PERCEPTION_RADIUS += 10

            elif event.key == pygame.K_DOWN:
                bird.PERCEPTION_RADIUS = max(
                    10,
                    bird.PERCEPTION_RADIUS - 10
                )
            elif event.key == pygame.K_1:
                bird.COHESION_WEIGHT += 0.01

            elif event.key == pygame.K_q:
                bird.COHESION_WEIGHT = max(
                    0,
                    bird.COHESION_WEIGHT - 0.01
                )

            elif event.key == pygame.K_2:
                bird.ALIGNMENT_WEIGHT += 0.01

            elif event.key == pygame.K_w:
                bird.ALIGNMENT_WEIGHT = max(
                    0,
                    bird.ALIGNMENT_WEIGHT - 0.01
                )

            # Изменение веса Separation
            elif event.key == pygame.K_3:
                bird.SEPARATION_WEIGHT += 0.01

            elif event.key == pygame.K_e:
                bird.SEPARATION_WEIGHT = max(
                    0,
                    bird.SEPARATION_WEIGHT - 0.01
                )

    if not paused:
        for current_bird in birds:
            current_bird.update(birds)

        simulation_steps += 1
    screen.fill(BACKGROUND)

    for current_bird in birds:
        current_bird.draw(screen)

    information = [
        f"Birds: {NUM_BIRDS}",
        f"Simulation steps: {simulation_steps}",
        f"Perception radius: {bird.PERCEPTION_RADIUS}",
        f"Cohesion: {bird.COHESION_WEIGHT:.2f}",
        f"Alignment: {bird.ALIGNMENT_WEIGHT:.2f}",
        f"Separation: {bird.SEPARATION_WEIGHT:.2f}",
        f"Status: {'PAUSED' if paused else 'RUNNING'}",
        "SPACE - Pause",
        "UP/DOWN - Change radius",
        "1/Q - Cohesion",
        "2/W - Alignment",
        "3/E - Separation"
    ]

    for index, line in enumerate(information):
        text_surface = font.render(
            line,
            True,
            TEXT_COLOR
        )

        screen.blit(text_surface, (20, 15 + index * 25))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
