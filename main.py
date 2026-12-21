import pygame

pygame.init() 

# settings
FPS = 60
PLAYER_SPEED = 5

# 1. Fenster
resolution = WIDTH, HEIGHT = (1024, 768)
screen = pygame.display.set_mode(resolution)
clock = pygame.time.Clock()

# Player
w, h = 100, 100
x = (WIDTH - w) // 2
y = (HEIGHT - h) // 2
player = pygame.Rect(x, y, w, h)


# 2. Game loop
running = True
while running:


    # 3. Event Handler
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False

    # Controles
        keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        player.x -= PLAYER_SPEED
    if keys[pygame.K_d]:
        player.x += PLAYER_SPEED
    if keys[pygame.K_w]:
        player.y -= PLAYER_SPEED
    if keys[pygame.K_s]:
        player.y += PLAYER_SPEED
    
    # Rendering
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 150, 0), player)
    pygame.display.flip()
    clock.tick(FPS)
            
pygame.quit()


    
