import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

BLOCK = 20

snake = [(100, 100)]
direction = (BLOCK, 0)

food = None

score = 0
level = 1
speed = 10

font = pygame.font.SysFont(None, 30)

def new_food():
    while True:
        pos = (random.randrange(0, WIDTH, BLOCK), random.randrange(0, HEIGHT, BLOCK))
        if pos not in snake:
            return {
                "pos": pos,
                "value": random.choice([1, 2, 3]),
                "spawn_time": pygame.time.get_ticks(),
                "lifetime": random.randint(3000, 7000)
            }

food = new_food()

running = True
while running:
    screen.fill((0, 0, 0))

    current_time = pygame.time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_UP] and direction != (0, BLOCK):
        direction = (0, -BLOCK)
    if keys[pygame.K_DOWN] and direction != (0, -BLOCK):
        direction = (0, BLOCK)
    if keys[pygame.K_LEFT] and direction != (BLOCK, 0):
        direction = (-BLOCK, 0)
    if keys[pygame.K_RIGHT] and direction != (-BLOCK, 0):
        direction = (BLOCK, 0)

    head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

    if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
        running = False

    if head in snake:
        running = False

    snake.insert(0, head)

    if current_time - food["spawn_time"] > food["lifetime"]:
        food = new_food()

    if head == food["pos"]:
        score += food["value"]
        food = new_food()
        if score % 3 == 0:
            level += 1
            speed += 2
    else:
        snake.pop()

    for part in snake:
        pygame.draw.rect(screen, (0, 255, 0), (*part, BLOCK, BLOCK))

    if food["value"] == 1:
        color = (255, 0, 0)
    elif food["value"] == 2:
        color = (255, 255, 0)
    else:
        color = (0, 0, 255)

    pygame.draw.rect(screen, color, (*food["pos"], BLOCK, BLOCK))

    time_left = max(0, (food["lifetime"] - (current_time - food["spawn_time"])) // 1000)
    screen.blit(font.render(f"Food time: {time_left}", True, (255,255,255)), (10,70))

    screen.blit(font.render(f"Score: {score}", True, (255,255,255)), (10,10))
    screen.blit(font.render(f"Level: {level}", True, (255,255,255)), (10,40))

    pygame.display.flip()
    clock.tick(speed)

pygame.quit()