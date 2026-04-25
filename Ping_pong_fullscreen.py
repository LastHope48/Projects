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
raket1_full=pygame.Rect(50,1920/2-50,20,100)
raket2_full=pygame.Rect(1870,screen_y/2,20,100)
speed_x=10
speed_y=10
speed_x_full=100
speed_y_full=100
top=pygame.Rect(screen_x/2,screen_y/2-50,30,30)
top_full=pygame.Rect(1920/2,1080/2-50,30,30)
clock=pygame.time.Clock()
count1=0
count2=0
font=pygame.font.SysFont("impact",30)
fullscreen=False
full_x=screen.get_width()
full_y=screen.get_height()
#EKRAN
while run:
    score_draw=font.render("Skor 1: {}       Skor 2: {}".format(count1,count2),True,(255,255,255))
    screen.fill((0,0,0))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
            sys.exit()
    keys=pygame.key.get_pressed()
    if keys[pygame.K_F11]:
            fullscreen = not fullscreen
            if fullscreen:
                screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
            else:
                    screen = pygame.display.set_mode((screen_x, screen_y))
    if fullscreen==False:
        if raket1.top<1:
            raket1.y=0
        if raket1.bottom>screen_y:
            raket1.y=screen_y-100
        if raket2.top<1:
            raket2.y=0
        if raket2.bottom>screen_y:
            raket2.y=screen_y-100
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
        if keys[pygame.K_DOWN]:
            raket2.y+=10
        if keys[pygame.K_UP]:
            raket2.y-=10
        if keys[pygame.K_s]:
            raket1.y+=10
        if keys[pygame.K_w]:
            raket1.y-=10
        top.x+=speed_x
        top.y+=speed_y
    elif fullscreen==True:
        if raket1_full.top<1:
            raket1.y=0
        if raket1_full.bottom>1080:
            raket1.y=1080-100
        if raket2_full.top<1:
            raket2.y=0
        if raket2_full.bottom>1080:
            raket2.y=screen_y-100
        if top_full.y>1080:
            speed_y*=-1
        if top_full.y<0:
            speed_y*=-1
        if top_full.x>1920:
            count1+=1
            top_full.y=1080/2
            top_full.x=1920/2
        if top_full.x<0:
            count2+=1
            top.y=screen_y/2
            top.x=screen_x/2
        if keys[pygame.K_s]:
            raket1_full.y+=10
        if keys[pygame.K_w]:
            raket1_full.y-=10
        if keys[pygame.K_DOWN]:
            raket2.y+=10
        if keys[pygame.K_UP]:
                raket2.y-=10
        top_full.x+=speed_x_full
        top_full.y+=speed_y_full
    if raket1.colliderect(top) or raket2.colliderect(top):
        speed_x+=1
        speed_y+=1
        speed_x*=-1
        speed_y*=-1
    if fullscreen==False:
        pygame.draw.rect(screen,(255,255,255),raket1)
        pygame.draw.rect(screen,(255,255,255),raket2)
        pygame.draw.ellipse(screen,(255,255,255),top)
        screen.blit(score_draw,(screen_x/2-30,20))
    elif fullscreen==True:
        pygame.draw.rect(screen,(255,255,255),raket1_full)
        pygame.draw.rect(screen,(255,255,255),raket2_full)
        pygame.draw.ellipse(screen,(255,255,255),top_full)
        screen.blit(score_draw,(1920/2-30,20))
    clock.tick(60)
    pygame.display.flip()
    