import pygame
import sys
pygame.init()
white=(255,255,255)
black=(0,0,0)
blue=(0,0,255)
font=pygame.font.SysFont("Timesnewroman",18)
point=0
tank=pygame.image.load(r"images\tank.png")
tank_x=450
tank_y=452
mermi_img=pygame.image.load(r"images\mermi.png")
ekran=pygame.display.set_mode((900,600))
green=(0,255,0)
clock=pygame.time.Clock()
run=True
mermiler=[]
now=False
shoot_cd=0
top_bg=50
top_sped_x=3
top_sped_y=3
top_x=450
top_y=300
win=False
kazan=font.render("KAZANDINIZ!",True,black)
while run:
    yazi1=font.render("Puan: {}".format(point),True,white,black)
    yazi1_back=yazi1.get_rect()
    yazi1_back.center=(30,30)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
            sys.exit()
    if win==False:
        ekran.fill(white)
        pygame.draw.rect(ekran,"#C5F7F4",(0,0,900,200))
        pygame.draw.rect(ekran,"#0E6120",(0,200,900,252))
        pygame.draw.rect(ekran,"#C56313",(0,452,900,600))
        pygame.draw.rect(ekran,"#7A3C09",(236,503,38,42))
        pygame.draw.rect(ekran,"#7A3C09",(138,490,38,42))
        pygame.draw.rect(ekran,"#7A3C09",(694,563,38,42))
        pygame.draw.rect(ekran,"#7A3C09",(450,503,38,42))
        pygame.draw.rect(ekran,"#7A3C09",(586,470,38,42))
        pygame.draw.rect(ekran,"#7A3C09",(840,470,38,42))
        # 24              24                     24                       24
        pygame.draw.line(ekran,"#14C43A",(245,356),(245,380))
        pygame.draw.line(ekran,"#14C43A",(346,245),(346,269))
        pygame.draw.line(ekran,"#14C43A",(100,245),(100,269))
        pygame.draw.line(ekran,"#14C43A",(94,356),(94,380))
        pygame.draw.line(ekran,"#14C43A",(500,300),(500,324))
        pygame.draw.line(ekran,"#14C43A",(418,400),(418,424))
        pygame.draw.line(ekran,"#14C43A",(684,374),(684,396))
        pygame.draw.line(ekran,"#14C43A",(769,258),(769,278))
        ekran.blit(tank,(tank_x,tank_y))
        pygame.draw.line(ekran,black,(0,452),(900,452),2)
        top=pygame.draw.circle(ekran,green,(top_x,top_y),top_bg,0)
        ekran.blit(yazi1,yazi1_back)
        top_x+=top_sped_x
        top_y+=top_sped_y
        if top_x<0:
            top_sped_x*=-1
        if top_x>900:
            top_sped_x*=-1
        if top_y<0:
            top_sped_y*=-1
        if top_y>452:
            top_sped_y*=-1
        if shoot_cd>0:
            shoot_cd-=1
        if top.collidelist(mermiler) !=-1:
            point+=1
            top_bg-=1
        if point>49:
            win=True
        keys=pygame.key.get_pressed()
        if keys[pygame.K_d]:
            tank_x+=5
        if keys[pygame.K_a]:
            tank_x-=5
        if tank_x>787:
            tank_x=787
        if tank_x<0:
            tank_x=0
        if keys[pygame.K_SPACE] and shoot_cd==0:
            tank_x_mermi = tank_x + 56.5
            tank_y_mermi = tank_y - 76

            # RECT mermi
            mermi_rect = pygame.Rect(tank_x_mermi, tank_y_mermi, 10, 20)
            mermiler.append(mermi_rect)

            shoot_cd = 60

        for mermi in mermiler:
            mermi.y -= 7
            ekran.blit(mermi_img, mermi)
    else:
        ekran.fill("#E4D54C")
        ekran.blit(kazan,(425,300))
    pygame.display.flip()
    clock.tick(60)