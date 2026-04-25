import pygame
import sys
pygame.init()
#Renkler
beyaz=(255,255,255)
siyah=(0,0,0)
mavi=(0,255,0)
kirmizi=(255,0,0)
yesil=(0,0,255)
k_gri=(90,90,90)
a_gri=(180,180,180)
# Sabit değerler
e=(1024,768)
ekran=pygame.display.set_mode(e,pygame.RESIZABLE)
ekran_en=ekran.get_width()
ekran_boy=ekran.get_height()
font=pygame.font.SysFont("arial",29)
yazi=font.render("Buton",True,beyaz)
yazi_ustunde=font.render("Buton",True,siyah)
run=True
while run:
    for event in pygame.event.get():
        mouse=pygame.mouse.get_pos()
        if event.type==pygame.QUIT:
            run=False
            sys.exit()
        if event.type==pygame.MOUSEBUTTONDOWN:
            if ekran_en/2 <= mouse[0] <= (ekran_en/2)+140 and ekran_boy/2<=mouse[1]<=(ekran_boy/2)+40:
                print("Butona Basıldı")
    ekran.fill(beyaz)
    pygame.draw.rect(ekran,k_gri,[ekran_en/2,ekran_boy/2,140,40])
    ekran.blit(yazi,((ekran_en/2+30),(ekran_boy/2+5)))
    if ekran_en/2 <= mouse[0] <= (ekran_en/2)+140 and ekran_boy/2<=mouse[1]<=(ekran_boy/2)+40:
        pygame.draw.rect(ekran,a_gri,[ekran_en/2,ekran_boy/2,140,40])
        ekran.blit(yazi_ustunde,((ekran_en/2+30),(ekran_boy/2+5)))   
    pygame.display.flip()