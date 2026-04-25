import pygame,random
import sys
pygame.init()
scr_x=800
scr_y=800
screen=pygame.display.set_mode((scr_x,scr_y))
pygame.display.set_caption("Topa tıkla!")
resim=pygame.image.load(r"C:\Users\Mehmet Serdar EREN\OneDrive\Müzik\Masaüstü\Python\Pygame\images\elma.png").convert()
rx=scr_x/2
ry=scr_y/2
run=True
speed=20
directs=["left","right","up","down"]
direct=None
clock=pygame.time.Clock()
TIMER_EVENT=pygame.USEREVENT+1
pygame.time.set_timer(TIMER_EVENT,60,loops=0)
font=pygame.font.SysFont("impact",30)
aciklama=font.render("5 hata yaparsan oyun kapanır...",True,(255,255,255))
count=0
count_win=10
def swap():
    global direct
    direct=random.choice(directs)
while run:
    screen.fill((0,0,0))
    resim_konum=screen.blit(resim,(rx,ry))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
        if event.type==TIMER_EVENT:
            swap()
        if event.type==pygame.MOUSEBUTTONDOWN:
            pos=pygame.mouse.get_pos()
            pos_x=pos[0]
            pos_y=pos[1]
            if resim_konum.collidepoint(pos_x,pos_y):
                print(str(pos_x)+" "+str(pos_y))
                print("Topa tıklandı!")
                count_win-=1
                print("Kazanmaya ",count_win," tıklama kaldı!")
            else:
                print("Tutturamadın...")
                count+=1
                print("Hata: ",count)
    if direct=="left" and rx>0:
        rx-=speed
    elif direct=="right" and rx<800-142:
        rx+=speed
    elif direct=="up" and ry>0:
        ry-=speed
    elif direct=="down" and ry<800-142:
        ry+=speed
    screen.blit(aciklama,(200,200))
    pygame.display.flip()
    clock.tick(60)
    if count>4:
        pygame.quit()
    if count_win<1:
        print("Kazandınız!!!!!!")
pygame.quit()
