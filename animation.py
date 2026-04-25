import pygame
import sys
from pygame import mixer
# EKRAN
pygame.init()
screen=pygame.display.set_mode((1024,768),pygame.RESIZABLE)
pygame.display.set_caption("Animation","snake.ico")
run=True
# Renkler ve Sesler
beyaz=(255,255,255)
mixer.init()
mixer.music.load("44.mp3")
mixer.music.play()
# ANİMASYON
frames=[
    pygame.image.load(r"images\1.png"),
    pygame.image.load(r"images\2.png"),
    pygame.image.load(r"images\3.png"),
    pygame.image.load(r"images\4.png"),
    pygame.image.load(r"images\5.png"),
    pygame.image.load(r"images\6.png"),
    pygame.image.load(r"images\7.png"),
    pygame.image.load(r"images\8.png")
]
frames_index=0
clock=pygame.time.Clock()
x=100
y=100
# ÇİZİLECEKLER
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
            sys.exit()
    screen.fill(beyaz)
    screen.blit(frames[frames_index],(x,y))
    frames_index+=1
    x+=10
    if frames_index>=len(frames):
        frames_index=0
    pygame.display.update()
    clock.tick(10)
