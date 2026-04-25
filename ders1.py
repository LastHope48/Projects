import pygame
ekran=pygame.display.set_mode((700,500))
run=True
green=(0,255,0)
blue=(0,0,255)
red=(255,0,0)
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
    ekran.fill((255,255,255))
    pygame.draw.circle(ekran,blue,(60,130),30)
    pygame.draw.rect(ekran,(255,0,0),pygame.Rect(60,60,100,70))
    pygame.draw.line(ekran,green,(60,130),(160,130),6)
    pygame.display.flip()
pygame.quit()