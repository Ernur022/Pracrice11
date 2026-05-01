import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

color = (255, 255, 255)
tool = "brush"

drawing = False
start_pos = None

colors = [(255,0,0), (0,255,0), (0,0,255), (255,255,0)]

running = True
while running:
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            drawing = True
            start_pos = event.pos
            for i, c in enumerate(colors):
                if pygame.Rect(i*50, 0, 50, 50).collidepoint(event.pos):
                    color = c

        if event.type == pygame.MOUSEBUTTONUP:
            drawing = False

            x1, y1 = start_pos
            x2, y2 = event.pos

            if tool == "rect":
                pygame.draw.rect(screen, color, (x1, y1, x2-x1, y2-y1))

            if tool == "circle":
                radius = int(((x2-x1)**2 + (y2-y1)**2) ** 0.5)
                pygame.draw.circle(screen, color, start_pos, radius)

            if tool == "square":
                size = min(abs(x2-x1), abs(y2-y1))
                pygame.draw.rect(screen, color, (x1, y1, size, size))

            if tool == "r_triangle":
                points = [(x1, y1), (x2, y1), (x1, y2)]
                pygame.draw.polygon(screen, color, points)

            if tool == "e_triangle":
                size = abs(x2 - x1)
                h = int((3**0.5 / 2) * size)
                points = [
                    (x1, y1),
                    (x1 + size, y1),
                    (x1 + size//2, y1 - h)
                ]
                pygame.draw.polygon(screen, color, points)

            if tool == "rhombus":
                cx = (x1 + x2) // 2
                cy = (y1 + y2) // 2
                points = [
                    (cx, y1),
                    (x2, cy),
                    (cx, y2),
                    (x1, cy)
                ]
                pygame.draw.polygon(screen, color, points)

    keys = pygame.key.get_pressed()

    if keys[pygame.K_1]:
        tool = "brush"
    if keys[pygame.K_2]:
        tool = "rect"
    if keys[pygame.K_3]:
        tool = "circle"
    if keys[pygame.K_4]:
        tool = "eraser"
    if keys[pygame.K_5]:
        tool = "square"
    if keys[pygame.K_6]:
        tool = "r_triangle"
    if keys[pygame.K_7]:
        tool = "e_triangle"
    if keys[pygame.K_8]:
        tool = "rhombus"

    if drawing:
        mouse = pygame.mouse.get_pos()

        if tool == "brush":
            pygame.draw.circle(screen, color, mouse, 5)

        if tool == "eraser":
            pygame.draw.circle(screen, (0,0,0), mouse, 10)

    for i, c in enumerate(colors):
        pygame.draw.rect(screen, c, (i*50, 0, 50, 50))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()