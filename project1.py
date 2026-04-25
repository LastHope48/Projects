import pygame
import sys
pygame.init()
ekran_x=600
ekran_y=600
ekran=pygame.display.set_mode((ekran_x,ekran_y))
run=True
font=pygame.font.SysFont("Timesnewroman",20)
baslik_font=pygame.font.SysFont("impact",30)
baslik=baslik_font.render("Savaş Oyunu",True,(255,255,255),(0,0,0))
aciklama=font.render("Savaşa Başla!",True,(0,0,0))
baslik_background=baslik.get_rect()
baslik_background.center=(300,100)
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
            sys.exit()
    ekran.fill((255,0,0))
    ekran.blit(baslik,baslik_background)
    pygame.draw.circle(ekran,(0,255,0),(300,410),60)
    ekran.blit(aciklama,(245,400))
    pygame.display.flip()
pygame.quit()
