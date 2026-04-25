import pygame
import sys
A=600
B=600
pygame.init()
ekran=pygame.display.set_mode((A,B))
pygame.display.set_caption("Savaş oyunu")
en_square=20
boy_square=20
x=200
y=200
speed_square=20
run=True
while run:
    pygame.time.delay(10)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
    keys=pygame.key.get_pressed()
    if (keys[pygame.K_a] or keys[pygame.K_LEFT]) and x>0:
        x-=speed_square
    if (keys[pygame.K_s] or keys[pygame.K_DOWN]) and y<B-boy_square:
        y+=speed_square
    if (keys[pygame.K_d] or keys[pygame.K_RIGHT]) and x<A-en_square:
        x+=speed_square
    if (keys[pygame.K_w] or keys[pygame.K_UP]) and y>0:
        y-=speed_square
    if keys[pygame.K_ESCAPE]:
        run=False
    ekran.fill((0,0,0))
    pygame.draw.rect(ekran,(255,0,0),(x,y,en_square,boy_square))
    pygame.display.flip()
pygame.quit()