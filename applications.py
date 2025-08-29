import pygame
import os

pygame.init()

screenx = 500
screeny = 500
Black = (0, 0, 0)
icon = pygame.image.load("icon.png")

window = pygame.display.set_mode((screenx, screeny))
pygame.display.set_icon(icon)
pygame.display.set_caption("Applications Menu")
font = pygame.font.SysFont(None, 40)
text_sur1 = font.render('Welcome to Applications Menu', True, Black)
text_rec1 = text_sur1.get_rect()
text_rec1.center = (screenx // 2, 60)
text_sur2 = font.render('Gnome Terminal', True, Black)
text_rec2 = text_sur1.get_rect()
text_rec2.center = (340, 130)
text_sur3 = font.render('Firefox', True, Black)
text_rec3 = text_sur1.get_rect()
text_rec3.center = (390, 170)
text_sur4 = font.render('Raspberry Pi Imager', True, Black)
text_rec4 = text_sur1.get_rect()
text_rec4.center = (320, 210)
text_sur5 = font.render('Exit', True, Black)
text_rec5 = text_sur1.get_rect()
text_rec5.center = (410, 250)
rect = pygame.Rect(30, 30, 20, 20)
rect_x = (screenx // 2)
rect_y = (screeny // 2)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if text_rec2.collidepoint(event.pos):
                os.system("gnome-terminal")
            if text_rec3.collidepoint(event.pos):
                os.system("firefox")
            if text_rec4.collidepoint(event.pos):
                os.system("rpi-imager")
            if text_rec5.collidepoint(event.pos):
                exit()
    window.fill((255, 255, 255))
    window.blit(text_sur1, text_rec1)
    window.blit(text_sur2, text_rec2)
    window.blit(text_sur3, text_rec3)
    window.blit(text_sur4, text_rec4)
    window.blit(text_sur5, text_rec5)
    pygame.display.flip()
