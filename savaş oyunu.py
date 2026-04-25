import pygame
import sys

pygame.init()
ekran = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

x, y = 400, 300  # objenin başlangıç konumu
hiz = 3          # hareket hızı
x1=pygame.image.load(r"C:\Users\Mehmet Serdar EREN\OneDrive\Müzik\Masaüstü\Python\Pygame\images\1x_right.png")
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            sys.exit()

    ekran.fill((255,255, 255))  # ekranı siyah yap

    # Fare konumu
    fare_x, fare_y = pygame.mouse.get_pos()

    # Basitçe x ve y'yi ayrı ayrı kontrol ederek hareket et
    if x < fare_x:
        x += hiz
        x1=pygame.image.load(r"C:\Users\Mehmet Serdar EREN\OneDrive\Müzik\Masaüstü\Python\Pygame\images\1x_right.png")
    if x > fare_x:
        x -= hiz
        x1=pygame.image.load(r"C:\Users\Mehmet Serdar EREN\OneDrive\Müzik\Masaüstü\Python\Pygame\images\1x_left.png")
    if y < fare_y:
        y += hiz
    if y > fare_y:
        y -= hiz

    # Objeyi çiz
    ekran.blit(x1,(x,y))

    pygame.display.update()
    clock.tick(60)
