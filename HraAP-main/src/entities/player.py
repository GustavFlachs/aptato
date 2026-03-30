import pygame
from src.config import WIDTH, HEIGHT

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__() # Zavolání konstruktoru nadřazené třídy Sprite
        
        # Prozatím použijeme zelený čtverec (později nahradíme obrázkem)
        self.image = pygame.Surface((40, 40))
        self.image.fill((0, 255, 0)) 
        
        # Rect slouží k určování pozice a kolizí
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 5

    def update(self):
        """Aktualizuje pozici hráče podle stisknutých kláves."""
        keys = pygame.key.get_pressed()
        
        # Pohyb do všech směrů (WSAD nebo šipky)
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.rect.y += self.speed
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
            
        # Omezení, aby hráč nevyjel mimo obrazovku
        self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))