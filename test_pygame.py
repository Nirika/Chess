import pygame
import sys

pygame.init()

screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("Pygame Diagnostic Test")

clock = pygame.time.Clock()
running = True

print("TEST STARTED")

while running:
    events = pygame.event.get()

    for event in events:
        print("EVENT RECEIVED:", event)

        if event.type == pygame.QUIT:
            print("CLOSE BUTTON DETECTED")
            running = False

        if event.type == pygame.KEYDOWN:
            print("KEY PRESSED:", event.key)

            if event.key == pygame.K_ESCAPE:
                running = False

    screen.fill((30, 30, 30))
    pygame.display.flip()
    clock.tick(30)

pygame.quit()
print("TEST FINISHED")
sys.exit()