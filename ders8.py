import pygame
from pygame import mixer
import sys
pygame.init()
#Muzik
mixer.init()
mixer.music.load("44.mp3")
ses_seviye=0.5
mixer.music.set_volume(ses_seviye)
mixer.music.play()
#Ekran
ekran=pygame.display.set_mode((1024,768))
pygame.display.set_caption("Animasyon")
#renkler ve resimler
beyaz=(255,255,255)
resim1=pygame.image.load(r"images\ders8\1.png")
resim2=pygame.image.load(r"images\ders8\2.png")
resim3=pygame.image.load(r"images\ders8\3.png")
#Fps
clock=pygame.time.Clock()
#Animasyon değerleri
direction="right"
i=1
x=10
y=10
speed=10
while True:
    ekran.fill(beyaz)
    if (i%2) == 0:
        resim=resim1
    else:
        resim=resim2
    if direction=="right":
        x+=5
        i +=1
        if x==1000:
            direction="down"
    if direction=="down":
        y+=5
        i+=1
        if y==200:
            direction="left"
    if direction=="left":
        x-=5
        i-=1
        if x==10:
            direction="up"
    if direction=="up":
        y-=5
        i-=1
        if y==10:
            direction="right"
    ekran.blit(resim,(x,y))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()
    clock.tick(speed)
    pygame.display.update()