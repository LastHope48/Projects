import pygame
import sys

pygame.init()

# Başlangıç boyutu
screen_width = 900
screen_height = 400
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Ping Pong F11")

clock = pygame.time.Clock()
font = pygame.font.SysFont("impact", 30)

# Raketler ve top
raket_width = 20
raket_height = 100
top_size = 30

raket1 = pygame.Rect(50, screen_height/2 - raket_height/2, raket_width, raket_height)
raket2 = pygame.Rect(screen_width - 70, screen_height/2 - raket_height/2, raket_width, raket_height)
top = pygame.Rect(screen_width/2 - top_size/2, screen_height/2 - top_size/2, top_size, top_size)

speed_x = 10
speed_y = 10

count1 = 0
count2 = 0

fullscreen = False
f11_pressed = False

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F11:
                if not f11_pressed:  # Tek seferlik tetikleme
                    fullscreen = not fullscreen
                    if fullscreen:
                        screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
                    else:
                        screen = pygame.display.set_mode((screen_width, screen_height))
                    f11_pressed = True
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_F11:
                f11_pressed = False

    keys = pygame.key.get_pressed()

    # Raket hareketi
    if keys[pygame.K_w]:
        raket1.y -= 10
    if keys[pygame.K_s]:
        raket1.y += 10
    if keys[pygame.K_UP]:
        raket2.y -= 10
    if keys[pygame.K_DOWN]:
        raket2.y += 10

    # Ekran sınırları
    screen_w, screen_h = screen.get_size()
    raket1.y = max(0, min(raket1.y, screen_h - raket_height))
    raket2.y = max(0, min(raket2.y, screen_h - raket_height))

    # Top hareketi
    top.x += speed_x
    top.y += speed_y

    if top.top <= 0 or top.bottom >= screen_h:
        speed_y *= -1
    if top.left <= 0:
        count2 += 1
        top.center = (screen_w/2, screen_h/2)
    if top.right >= screen_w:
        count1 += 1
        top.center = (screen_w/2, screen_h/2)

    # Çarpışma
    if raket1.colliderect(top) or raket2.colliderect(top):
        speed_x *= -1

    # Çizim
    screen.fill((0,0,0))
    pygame.draw.rect(screen, (255,255,255), raket1)
    pygame.draw.rect(screen, (255,255,255), raket2)
    pygame.draw.ellipse(screen, (255,255,255), top)
    score_draw = font.render(f"Skor 1: {count1}    Skor 2: {count2}", True, (255,255,255))
    screen.blit(score_draw, (screen_w/2 - score_draw.get_width()/2, 20))

    pygame.display.flip()
    clock.tick(60)
