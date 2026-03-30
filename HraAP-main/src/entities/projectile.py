import pygame
import math
from src.config import WIDTH, HEIGHT

class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y, target_x, target_y):
        super().__init__()
        # Střela bude malý žlutý čtvereček
        self.image = pygame.Surface((10, 10))
        self.image.fill((255, 255, 0)) 
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 10
        
        # Výpočet úhlu a směru k myši
        angle = math.atan2(target_y - y, target_x - x)
        self.dx = math.cos(angle) * self.speed
        self.dy = math.sin(angle) * self.speed
        
        # Ukládáme pozici jako desetinné číslo (float) pro plynulejší a přesnější pohyb
        self.pos_x = float(x)
        self.pos_y = float(y)

    def update(self):
        # Posun střely
        self.pos_x += self.dx
        self.pos_y += self.dy
        self.rect.centerx = int(self.pos_x)
        self.rect.centery = int(self.pos_y)
        
        # Optimalizace: Pokud střela vyletí z obrazovky, smažeme ji z paměti
        if (self.rect.right < 0 or self.rect.left > WIDTH or 
            self.rect.bottom < 0 or self.rect.top > HEIGHT):
            self.kill() # Metoda pygame, která objekt bezpečně smaže ze všech skupin