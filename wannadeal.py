import pygame,sys,os
from pygame import mixer as mix
mix.init()
TITLE="Wanna deal?"
pygame.init()
screen=pygame.display.set_mode((800,800),pygame.RESIZABLE)
pygame.display.set_caption(TITLE)
run=True
path = r"C:\Users\Mehmet Serdar EREN\Desktop\Python\Pygame\sounds\boom.wav"
print("Dosya gerçek mi yoksa ben mi şizofrenim? ", os.path.exists(path))
handshake=pygame.image.load(r"images\handshake.png").convert_alpha()
r=pygame.image.load(r"images\r.jpg").convert()
lvl=0
tik=pygame.image.load(r"images\tik.png").convert_alpha()
carpi=pygame.image.load(r"images\xr.png").convert_alpha()
no=pygame.image.load(r"images\olmaz.png").convert_alpha()
x_ratio_tik = 100 / 800   # = 0.875
y_ratio_tik = 600 / 800   # = 0.125
x_ratio_carpi = 600 / 800   # = 0.875
y_ratio_carpi = 600 / 800   # = 0.125
font=pygame.font.SysFont("arial",50)
font_small=pygame.font.SysFont("arial",20)
wannadeal_print=font.render("Wanna deal?",True,(0,0,0))
message_print=font_small.render("Tamamdir, simdi kredi kart numarani 983844793 sayisiyla biten numaraya mesaj at",True,(0,0,0))
anger_print=font_small.render("O zaman kendim alirim...",True,(255,0,0))
fps=30
timer=300
cd=0
lvl1_true=False
lvl_2_playonce=False
clock=pygame.time.Clock()
try:
    boom=mix.Sound(path)
    boom.set_volume(2)
except Exception as e:
    print(e)
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
            sys.exit()
    current_wid,current_hei=screen.get_size()
    keys=pygame.key.get_pressed()
    if lvl==0:
        x_handshake=(current_wid-handshake.get_width())/2
        y_handshake=(current_hei-handshake.get_height())/2
        x_tik=x_ratio_tik*current_wid
        y_tik=y_ratio_tik*current_hei
        x_carpi=x_ratio_carpi*current_wid
        y_carpi=y_ratio_carpi*current_hei
        screen.fill((255,255,255))
        screen.blit(handshake,(x_handshake,y_handshake))
        screen.blit(tik,(x_tik,y_tik))
        screen.blit(carpi,(x_carpi,y_carpi))
        screen.blit(wannadeal_print,(current_wid/2-123,current_hei/2-100))
        if keys[pygame.K_1]:
            if cd<1:
                cd=40
                lvl=1
        elif keys[pygame.K_2]:
            if cd<1:
                cd=40
                lvl=2
    if lvl==1:
        screen.fill((255,255,255))
        screen.blit(message_print,(current_wid/2-300,current_hei/2-100))
        screen.blit(no,(current_wid-100-no.get_width(),current_hei/2+100))
        if keys[pygame.K_1]:
            if cd<1:
                cd=40
                lvl1_true=True
    if lvl==1 and lvl1_true==True:
        screen.fill((255,255,255))
        screen.blit(message_print,(current_wid/2-300,current_hei/2-100))
        screen.blit(no,(current_wid-100-no.get_width(),current_hei/2+100))
        screen.blit(anger_print,(current_wid/2-100,current_hei/2))
        timer-=1
        if timer<1:
            pygame.quit()
            sys.exit()
    if lvl==2:
        screen.fill((255,255,255))
        screen.blit(r,(0,0))
        if lvl_2_playonce==False:
            boom.play(0)
            lvl_2_playonce=True
        timer-=1
        if timer<1:
            pygame.quit()
            sys.exit()
    cd-=1
    pygame.display.flip()
    clock.tick(fps)
pygame.quit()
