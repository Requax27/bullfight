import pygame

pygame.init()

BLACK = (0,0,0)
WHITE = (255, 255, 255)
BLUE = (0,0,255)
GREEN = (0,255,0)
RED = (255,0,0)

size   = [1000, 700]
screen = pygame.display.set_mode(size)

pygame.display.set_caption("BullFight")

done = False
clock = pygame.time.Clock()

while not done:

    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                Y = Y - 10
            elif event.key == pygame.K_DOWN:
                Y = Y + 10
            elif event.key == pygame.K_RIGHT:
                X = X + 10
            elif event.key == pygame.K_LEFT:
                X = X - 10


    screen.fill(WHITE)

    pygame.draw.rect(screen, BLACK, [pygame.mouse.get_pos()[0] - 15, pygame.mouse.get_pos()[1] - 25, 30, 50])

    pygame.display.flip()

pygame.quit()