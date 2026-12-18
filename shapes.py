import pygame

pygame.init()

WIDTH=600
HEIGHT=600

screen=pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Shapes in Pygame")


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()


    screen.fill("orange")
    pygame.draw.rect(screen, "red",(250, 200, 100, 180))
    pygame.draw.circle(screen, "cyan",(300, 145), 55)
    pygame.draw.line(screen, "black", (180, 300), (255, 200), 10)
    pygame.draw.line(screen, "black", (400, 300), (350, 200), 10)
    pygame.draw.polygon(screen, "red", [(360, 145),(375, 140),(385, 155)])
    pygame.draw.circle(screen, "cyan",(450, 145), 55, 5)

    pygame.display.update()
