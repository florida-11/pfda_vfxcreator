import pygame

def main():

    pygame.init()
    pygame.display.set_caption("Particle Imagineer")
    clock = pygame.time.Clock()
    dt = 0

    resolution = (800, 600)
    screen = pygame.display.set_mode(resolution)

    running = True
    while running:

        #Event Loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        #Update Event


        #Render / Display
        background = pygame.Color(12, 15, 24)
        screen.fill(background)
        pygame.display.flip()

        dt = clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()