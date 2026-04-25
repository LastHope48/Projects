import pygame
import pygame.mixer
import sys
import tkinter as tk
from tkinter import messagebox
pygame.init()
mixer=pygame.mixer
mixer.init()
run=True
WIDTH=1000
HEIGHT=700
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Combat Initiation")
font=pygame.font.SysFont("Timesnewroman",30)
start_print=font.render("Oyuna başlamak için dokunun!",True,(255,255,255),(255,0,0))
start_print_back=start_print.get_rect(center=(WIDTH/2,200))
lvl=0
start=pygame.image.load(r"C:\Users\Mehmet Serdar EREN\Desktop\Python\Pygame\images\start.png")
start_work=start.get_rect(center=(WIDTH/2,HEIGHT/2))
class encounter:
    def __init__(self,x,y,color,width,height,direction):
        self.x=x
        self.y=y
        self.color=color
        self.width=width
        self.height=height
        self.direction=direction
    def move(self,direction):
        if direction=="left":
            self.x-=1
        if direction=="right":
            self.x+=1
        if direction=="up":
            self.y-=1
        if direction=="down":
            self.y+=1
class character:
    def __init__(self,x,y,color,width,height):
        self.x=x
        self.y=y
        self.color=color
        self.width=width
        self.height=height
    def properties(self):
        print(f"Renk: {self.color} genişlik: {self.width} yükseklik: {self.height}")
encounter1=encounter(HEIGHT/2,WIDTH/2,(255,255,255),100,100,"right")
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
            pygame.quit()
            sys.exit()
        if event.type==pygame.MOUSEBUTTONDOWN:
            if start_work.collidepoint(event.pos) and lvl==0:
                lvl=1
                print("Başlatılıyor...")
    keys=pygame.key.get_pressed()
    if lvl==0:
        screen.fill((255,255,255))
        screen.blit(start,start_work)
        screen.blit(start_print,start_print_back)
    if lvl==1:
        pygame.draw.rect(screen,encounter1.color,(encounter1.x,encounter1.y,encounter1.width,encounter1.height))
    pygame.display.flip()
pygame.quit()
