#İÇE AKTARMA
import pygame
import sys
#BAŞLANGIÇ
pygame.init()
screen_x=900
screen_y=400
screen=pygame.display.set_mode((screen_x,screen_y))
run=1
raket1=pygame.Rect(50,screen_y/2-50,20,100)
raket2=pygame.Rect(850,screen_y/2,20,100)
speed_x=10
speed_y=10
top=pygame.Rect(screen_x/2,screen_y/2-50,30,30)
clock=pygame.time.Clock()
count1=0
count2=0
five=pygame.image.load(r"C:\Users\Mehmet Serdar EREN\Desktop\Python\Pygame\images\ch_5.png")
ten=pygame.image.load(r"C:\Users\Mehmet Serdar EREN\Desktop\Python\Pygame\images\ch_10.png")
twenty=pygame.image.load(r"C:\Users\Mehmet Serdar EREN\Desktop\Python\Pygame\images\ch_20.png")
infinity=pygame.image.load(r"C:\Users\Mehmet Serdar EREN\Desktop\Python\Pygame\images\ch_infini.png")
font=pygame.font.SysFont("impact",30)
choose_print=font.render("Seçmek   için   klavyenizi   kullanın",True,(255,255,255))
lvl=0
choosed=None
choosed_infinity=False
win_1_print=font.render("Oyuncu 1 kazandı!",True,(255,255,255))
win_2_print=font.render("Oyuncu 2 kazandı!",True,(255,255,255))
#EKRAN
while run:
    keys=pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
            sys.exit()
    if lvl==0:
        screen.blit(five,(100,200))
        screen.blit(ten,(300,200))
        screen.blit(twenty,(500,200))
        screen.blit(infinity,(700,200))
        screen.blit(choose_print,(300,50))
        if keys[pygame.K_1]:
            choosed=5
            lvl=1
        if keys[pygame.K_2]:
            choosed=10
            lvl=1
        if keys[pygame.K_3]:
            choosed=20
            lvl=1
        if keys[pygame.K_4]:
            choosed=-1
            choosed_infinity=True
            lvl=1
    if lvl==1:
        score_draw=font.render("Skor 1: {}       Skor 2: {}".format(count1,count2),True,(255,255,255))
        screen.fill((0,0,0))
        if keys[pygame.K_s]:
            raket1.y+=10
        if keys[pygame.K_w]:
            raket1.y-=10
        if raket1.top<1:
            raket1.y=0
        if raket1.bottom>screen_y:
            raket1.y=screen_y-100
        if keys[pygame.K_DOWN]:
            raket2.y+=10
        if keys[pygame.K_UP]:
            raket2.y-=10
        if raket2.top<1:
            raket2.y=0
        if raket2.bottom>screen_y:
            raket2.y=screen_y-100
        top.x+=speed_x
        top.y+=speed_y
        if raket1.colliderect(top) or raket2.colliderect(top):
            speed_x+=1
            speed_y+=1
            speed_x*=-1
            speed_y*=-1
        if top.y>screen_y:
            speed_y*=-1
        if top.y<0:
            speed_y*=-1
        if top.x>screen_x:
            count1+=1
            top.y=screen_y/2
            top.x=screen_x/2
        if top.x<0:
            count2+=1
            top.y=screen_y/2
            top.x=screen_x/2   
        if count1>choosed-1 and choosed_infinity==False:
            lvl=2
        if count2>choosed-1 and choosed_infinity==False:
            lvl=3
        pygame.draw.rect(screen,(255,255,255),raket1)
        pygame.draw.rect(screen,(255,255,255),raket2)
        pygame.draw.ellipse(screen,(255,255,255),top)
        screen.blit(score_draw,(screen_x/2-30,20))
    if lvl==2:
        screen.fill(("#FEE71B"))
        screen.blit(win_1_print,(900/2-100,400/2))
    if lvl==3:
        screen.fill(("#FEE71B"))
        screen.blit(win_2_print,(900/2-100,400/2))
    clock.tick(60)
    pygame.display.flip()
pygame.quit()
