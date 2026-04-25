import pygame,random
pygame.init()
black=[0,0,0]
white=[255,255,255]
boyut=[600,400]
ekran=pygame.display.set_mode(boyut)
pygame.display.set_caption("Kar Animasyonu")
karlar=[]
for i in range(50):
    x=random.randint(0,700)
    y=random.randint(0,500)
    karlar.append([x,y])
clock=pygame.time.Clock()
run=True
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
    ekran.fill(black)
    for i in range(len(karlar)):
        pygame.draw.circle(ekran,white,karlar[i],2)
        karlar[i][1] += 1
        if karlar[i][1]>400:
            y=random.randrange(-50,-10)
            karlar[i][1]=y
            x=random.randrange(0,600)
            karlar[i][1]=x
    pygame.display.flip()
    clock.tick(30)
pygame.quit()
