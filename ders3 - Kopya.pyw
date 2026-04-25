import pygame
import sys
pygame.init()
x=500
y=600
ekran=pygame.display.set_mode((x,y))
run=True
red=(255,0,0)
blue=(0,255,0)
font=pygame.font.SysFont('arial',18)
font2=pygame.font.SysFont("Timesnewroman",25)
font3=pygame.font.SysFont("impact",70)
yazi=font.render("Miribaaa",True,red,(0,0,0))
yazi2=font2.render("WOOOOOOO",True,blue)
yazi3=font3.render("Boz",True,blue)
yazikutusu=yazi.get_rect()
yazikutusu.center=(x//2,y//2)
while run:
    ekran.fill((255,255,255))
    ekran.blit(yazi,yazikutusu)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
            sys.exit()
    ekran.blit(yazi2,(200,250))
    ekran.blit(yazi3,(400,211))
    pygame.display.flip()