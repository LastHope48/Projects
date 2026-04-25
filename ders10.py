import pygame
import sys
pygame.init()
green=(0,255,0)
red=(255,0,0)
black=(0,0,0)
white=(255,255,255)
FPS=50
fpsclock=pygame.time.Clock()
x_Pos=300
y_Pos=200
x_sped=5
y_sped=5
ekran_x=500
ekran_y=400
ekran=pygame.display.set_mode((ekran_x,ekran_y),pygame.RESIZABLE)
pygame.display.set_caption("PING PONG!")
run=True
while run:
    ekran.fill(black)
    pygame.draw.line(ekran,white,(0,0),(0,ekran_y),2)
    pygame.draw.line(ekran,white,(0,ekran_y),(ekran_x,ekran_y),2)
    pygame.draw.line(ekran,white,(ekran_x,ekran_y),(ekran_x,0),2)
    pygame.draw.line(ekran,white,(0,0),(ekran_x,0),2)
    pygame.draw.circle(ekran,green,(x_Pos,y_Pos),10,0)
    pygame.draw.circle(ekran,red,(x_Pos,y_Pos),5,0)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
            sys.exit()
    x_Pos+=x_sped
    y_Pos+=y_sped
    if x_Pos>490 or x_Pos <10:
        x_sped*=-1
    if y_Pos>390 or y_Pos<10:
        y_sped*=-1
    pygame.display.flip()
    fpsclock.tick(FPS)