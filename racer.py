import pygame
import random

pygame.init()

WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
RED = (200, 0, 0)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
player = pygame.Rect(180, 500, 40, 60)
speed = 5

enemy = pygame.Rect(random.randint(0, 360), 0, 40, 60)
enemy_speed = 5

coins = []
coin_count = 0
N = 5
font = pygame.font.SysFont(None, 30)

running = True
while running:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= speed
    if keys[pygame.K_RIGHT]:
        player.x += speed

    if player.x < 0:                  
        player.x = 0
    if player.x > WIDTH - 40:         
        player.x = WIDTH - 40

    enemy.y += enemy_speed
    if enemy.y > HEIGHT:
        enemy.y = 0
        enemy.x = random.randint(0, 360)
    
    if player.colliderect(enemy):     
        print("GAME OVER")           
        running = False

    if random.randint(1, 40) == 1:
        coin_type = random.choice([1, 2, 3])  
        coin = {                              
            "rect": pygame.Rect(random.randint(0, 380), 0, 20, 20),
            "value": coin_type
        }
        coins.append(coin)

    for coin in coins[:]:
        coin["rect"].y += 4
        if player.colliderect(coin["rect"]):
            coin_count += coin["value"] 
            coins.remove(coin)
            if coin_count % N == 0:            
                enemy_speed += 1               
                print("Speed increased!")
            
        elif coin["rect"].y > HEIGHT:          
            coins.remove(coin)
    pygame.draw.rect(screen, RED, player)
    pygame.draw.rect(screen, WHITE, enemy)

    for coin in coins:
        if coin["value"] == 1:     
            color = YELLOW
        elif coin["value"] == 2:   
            color = GREEN
        else:                      
            color = BLUE
        pygame.draw.circle(screen, color, coin["rect"].center, 10)

    text = font.render(f"Coins: {coin_count}", True, WHITE)
    screen.blit(text, (250, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()