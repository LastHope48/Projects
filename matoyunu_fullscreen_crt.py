import pygame
import sys
import pygame.mixer
pygame.init()
mixer=pygame.mixer
mixer.init()
mouse_locked = False
class ImageButton:
    def __init__(self, image, x, y, callback):
        self.image = image
        self.rect = image.get_rect(topleft=(x, y))
        self.callback = callback

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.callback()

# EKRAN ÖZELLİKLERİ
WIDTH=1000
HEIGHT=700
run=True
lvl=1
pygame.display.set_caption("Matematik oyunu =)")
screen=pygame.display.set_mode((WIDTH,HEIGHT),pygame.FULLSCREEN)
# DOSYALAR
background=pygame.image.load(r"C:\Users\Mehmet Serdar EREN\Desktop\Python\Pygame\images\background_pro.jpg")
start=pygame.image.load(r"C:\Users\Mehmet Serdar EREN\Desktop\Python\Pygame\images\start.png")
ch1=pygame.image.load(r"C:\Users\Mehmet Serdar EREN\Desktop\Python\Pygame\images\secenek1.png")
ch2=pygame.image.load(r"C:\Users\Mehmet Serdar EREN\Desktop\Python\Pygame\images\secenek2.png")
info=pygame.image.load(r"C:\Users\Mehmet Serdar EREN\Desktop\Python\Pygame\images\info2.png")
diva_chase=mixer.Sound(r"C:\Users\Mehmet Serdar EREN\Desktop\Python\Pygame\sounds\diva_chase.wav")
diva_chase.set_volume(0.5)
font=pygame.font.SysFont("Timesnewroman",30)
font2=pygame.font.SysFont("Timesnewroman",50)
# YAZILAR
start_print=font.render("Matematik oyununa hoş geldiniz, başlamak için butona basınız...",True,(0,0,0),(255,255,255))
start_print_back=start_print.get_rect(center=(HEIGHT/2+200,100))
soru1=font.render("3 bölü 15 + 7 bölü 5?",True,(255,255,255),(0,0,255))
soru1_back=soru1.get_rect(center=(WIDTH/2,100))
soru1_cevap1=font.render("24 bölü 15",True,(0,0,0))
soru1_cevap2=font.render("10 bölü 20",True,(0,0,0))
lose=font2.render("KAYBETTİNİZ",True,(255,255,255))
text_soru2=""
text_soru3=""
text_soru4=""
activate=False
input_box=pygame.Rect(50,HEIGHT/2,900,50)
soru2=font.render("29 bölü 13 çarpı 23 bölü 8",True,(255,255,255),(0,0,255))
soru2_back=soru2.get_rect(center=(WIDTH/2,100))
soru3=font.render("28 bölü 84 eksi 35 bölü 7",True,(255,255,255),(0,0,255))
soru3_back=soru3.get_rect(center=(WIDTH/2,100))
soru4=font.render("26 bölü 35 artı 938 bölü 105",True,(255,255,255),(0,0,255))
soru4_back=soru4.get_rect(center=(WIDTH/2,100))
writable_info=font.render("Bu kutuya yazı yazabilirsiniz!",True,(255,255,255),(255,0,0))
writable_info_back=writable_info.get_rect(center=(330,input_box.y-40))
# RENKLER
color_active=pygame.Color("dodgerblue2")
color_pasive=pygame.Color("gray15")
color=color_pasive
# FONKSİYONLAR
def start_work_func():
    global lvl
    if lvl==1:
        lvl=2
def soru1_correct():
    global lvl,mouse_locked
    if lvl==2:
        lvl=3
        mouse_locked=True
def wrong_img():
    global lvl,mouse_locked
    if lvl==2:
        lvl=0
        mouse_locked=True
# ÇALIŞAN BUTONLAR
start_work=ImageButton(start,int(WIDTH/2-60),400,start_work_func)
soru1_cevap1_work=ImageButton(ch1,(400-ch1.get_width()),HEIGHT/2,soru1_correct)
soru1_cevap2_work=ImageButton(ch2,600,HEIGHT/2,wrong_img)
# EKRAN
clock=pygame.time.Clock()
# DEĞİŞKENLER
lose_timer=10
TIMER_EVENT= pygame.USEREVENT+1
played=False
pygame.time.set_timer(TIMER_EVENT,1000)
enter_pressed=False
# KLAVYE
keys = [
    ["1","2","3","4","5"],
    ["6","7","8","9","0"],
    ["bölü"],
    ["SİL","ENTER","HEPSİNİ SİL"]
]

key_rects = []
key_w, key_h = 150,55
start_x, start_y = 200, HEIGHT-300

for row_i, row in enumerate(keys):
    for col_i, key in enumerate(row):
        rect = pygame.Rect(
            start_x + col_i*(key_w+10),
            start_y + row_i*(key_h+10),
            key_w, key_h
        )
        key_rects.append((key, rect))

while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
            sys.exit()
        if lvl==1:
            start_work.handle_event(event)
        if lvl == 2 and event.type == pygame.MOUSEBUTTONDOWN and not mouse_locked:
            if soru1_cevap1_work.rect.collidepoint(event.pos):
                soru1_correct()
                continue   # ←←← BUNU EKLE
            elif soru1_cevap2_work.rect.collidepoint(event.pos):
                wrong_img()
                continue   # ←←← BUNU DA

        if event.type==pygame.MOUSEBUTTONUP:
            mouse_locked=False
        if event.type==TIMER_EVENT:
            if lvl==0:
                lose_timer-=1
        if event.type == pygame.MOUSEBUTTONDOWN and lvl in (3,4,5):
            clicked_key = False   # 👈 EN ÖNEMLİ SATIR

            for key, rect in key_rects:
                if rect.collidepoint(event.pos):
                    clicked_key = True

                    if key == "SİL":
                        if lvl == 3:
                            text_soru2 = text_soru2[:-1]
                        elif lvl == 4:
                            text_soru3 = text_soru3[:-1]
                        elif lvl == 5:
                            text_soru4 = text_soru4[:-1]
                    elif key == "HEPSİNİ SİL":
                        if lvl == 3:
                            text_soru2 = ""
                        elif lvl == 4:
                            text_soru3 = ""
                        elif lvl == 5:
                            text_soru4 = ""

                    elif key == "ENTER":
                        if lvl == 3 and text_soru2 == "667 bölü 104":
                            lvl = 4
                        elif lvl == 4 and text_soru3 == "392 bölü 84":
                            lvl = 5
                        elif lvl == 5 and text_soru4 == "1016 bölü 105":
                            lvl = 6
                        else:
                            lvl = 0

                    elif key == "bölü":
                        if lvl == 3:
                            text_soru2 += " bölü "
                        elif lvl == 4:
                            text_soru3 += " bölü "
                        elif lvl == 5:
                            text_soru4 += " bölü "

                    elif key.isdigit():
                        if lvl == 3:
                            text_soru2 += key
                        elif lvl == 4:
                            text_soru3 += key
                        elif lvl == 5:
                            text_soru4 += key

                    break   # 👈 TUŞ BULUNDU, DÖNGÜ BİTTİ

    # 🔒 TUŞA BASILMADIYSA → HİÇBİR ŞEY YAPMA

    if lvl==0:
        screen.fill((255,0,0))
        screen.blit(lose,(WIDTH/2-lose.get_width()/2,HEIGHT/2-lose.get_height()/2))
    if lvl==1:
        screen.blit(background,(0,0))
        screen.blit(start_print,start_print_back)
        start_work.draw(screen)
    if lvl==2:
        screen.blit(background,(0,0))
        screen.blit(soru1,soru1_back)
        soru1_cevap1_work.draw(screen)
        soru1_cevap2_work.draw(screen)
        screen.blit(soru1_cevap1,(400-200,HEIGHT/2+ch2.get_height()/2-20))
        screen.blit(soru1_cevap2,(600+ch2.get_width()/2-55,HEIGHT/2+ch2.get_height()/2-20))
    if lvl==3:
        screen.blit(background,(0,0))
        screen.blit(soru2,soru2_back)
        # Yazının çizimi
        txt_surface=font.render(text_soru2,True,(255,255,255))
        screen.blit(txt_surface,(input_box.x+5,input_box.y+10))
        screen.blit(info,(50,input_box.y-70))
        screen.blit(writable_info,writable_info_back)
        # Kutu çizimi
        pygame.draw.rect(screen,color,input_box,3)
        for key, rect in key_rects:
            pygame.draw.rect(screen, (50,50,50), rect, border_radius=8)
            txt = font.render(key, True, (255,255,255))
            screen.blit(txt, txt.get_rect(center=rect.center))
    if lvl==4:
        screen.blit(background,(0,0))
        screen.blit(soru3,soru3_back)
        txt_surface_soru3=font.render(text_soru3,True,(255,255,255))
        screen.blit(txt_surface_soru3,(input_box.x+5,input_box.y+10))
        screen.blit(info,(50,input_box.y-70))
        screen.blit(writable_info,writable_info_back)
        pygame.draw.rect(screen,color,input_box,3)
        for key, rect in key_rects:
            pygame.draw.rect(screen, (50,50,50), rect, border_radius=8)
            txt = font.render(key, True, (255,255,255))
            screen.blit(txt, txt.get_rect(center=rect.center))
    if lvl==5:
        screen.blit(background,(0,0))
        screen.blit(soru4,soru4_back)
        txt_surface_soru4=font.render(text_soru4,True,(255,255,255))
        screen.blit(txt_surface_soru4,(input_box.x+5,input_box.y+10))
        screen.blit(info,(50,input_box.y-70))
        screen.blit(writable_info,writable_info_back)
        pygame.draw.rect(screen,color,input_box,3)
        for key, rect in key_rects:
            pygame.draw.rect(screen, (50,50,50), rect, border_radius=8)
            txt = font.render(key, True, (255,255,255))
            screen.blit(txt, txt.get_rect(center=rect.center))
    if lvl==6:
        screen.blit(background,(0,0))
    if lvl==7:
        screen.fill("#E9D222")
        if played==False:
            diva_chase.play(1)
            played=True
    if lose_timer==0 and lvl==0:
        pygame.quit()
        sys.exit()
    pygame.display.flip()
    clock.tick(45)
pygame.quit()
