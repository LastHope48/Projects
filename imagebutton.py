import pygame

class ImageButton:
    def __init__(self, image, x, y, callback):
        self.image = image
        self.rect = image.get_rect(topleft=(x, y))
        self.callback = callback

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.callback()    # tıklanınca fonksiyon çalışır
