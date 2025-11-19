import pygame
pygame.init()

width, height = 640, 480

screen = pygame.display.set_mode((width, height))

pygame.display.set_caption("My first game screen")

background_color = (0, 0, 0)

rect_width, rect_height = 150, 80
rect_color = (255, 0, 0)

rect_x = (width - rect_width) // 2
rect_y = (height - rect_height) // 2

font = pygame.font.SysFont(None, 48)
text_color = (255, 255, 255)
text = font.render("Welcome!", True, text_color)

text_rect = text.get_rect(center=(width // 2, rect_y - 50))
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(background_color)
    pygame.draw.rect(screen, rect_color, (rect_x, rect_y, rect_width, rect_height))
    screen.blit(text, text_rect)
    pygame.display.flip()
pygame.quit()