import pygame
from pygame import mixer
import sys
pygame.init()
mixer.init()
mixer.music.load("kushit.mp3")
yum_seviye=0.5
mixer.music.set_volume(yum_seviye)
mixer.music.play()
run=True
while run:
    print("Durdurmak için d tuşuna basın. Çalmak için s")
    print("sesi açmak için w tuşuna basın. Azaltmak için e")
    print("Çıkış yapmak için q tuşuna basın.")
    girdi=input(" ")
    if girdi=="d":
        mixer.music.stop()
    elif girdi == "s":
        mixer.music.play()
    elif girdi=="w":
        yum_seviye+=0.5
        mixer.music.set_volume(yum_seviye)
        print(yum_seviye)
    elif girdi=="e":
        yum_seviye-=0.5
        mixer.music.set_volume(yum_seviye)
        print(yum_seviye)
    elif girdi=="q":
        pygame.quit()
        sys.exit("")