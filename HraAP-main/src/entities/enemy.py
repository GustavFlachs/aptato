import pygame
import math

# ZÁKLADNÍ TŘÍDA (Rodič)
class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, color, target):
        super().__init__()
        self.image = pygame.Surface((30, 30))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=(x, y))
        self.target = target # Cíl (hráč), za kterým půjdou
        self.speed = 0 # Defaultní rychlost, přepíšeme u potomků

    def update(self):
        """Tuto metodu přepíšeme v každé podtřídě jinak (Polymorfismus)"""
        pass


# PRVNÍ SPECIFICKÝ NEPŘÍTEL (Potomek)
class Zombie(Enemy):
    def __init__(self, x, y, target):
        # Zavoláme konstruktor rodiče a předáme mu červenou barvu
        super().__init__(x, y, (255, 0, 0), target) 
        self.speed = 2 # Zombík je pomalejší
        
    def update(self):
        # Polymorfismus v praxi: Zombík má vlastní logiku pohybu
        # Vypočítáme směr k hráči
        dx = self.target.rect.centerx - self.rect.centerx
        dy = self.target.rect.centery - self.rect.centery
        vzdalenost = math.hypot(dx, dy) # Pythagorova věta pro zjištění vzdálenosti
        
        # Pokud nejsme úplně na hráči, pohneme se jeho směrem
        if vzdalenost > 0:
            self.rect.x += int((dx / vzdalenost) * self.speed)
            self.rect.y += int((dy / vzdalenost) * self.speed)

            # src/entities/enemy.py
# ... (tady nahoře máš třídu Enemy a Zombie) ...

class Sprinter(Enemy):
    def __init__(self, x, y, target):
        # Tyrkysová barva (R=0, G=255, B=255)
        super().__init__(x, y, (0, 255, 255), target) 
        self.speed = 5 # Sprinter je mnohem rychlejší než Zombie (ta má rychlost 2)
        
    def update(self):
        # Polymorfismus: Sprinter se hýbe stejně jako zombie, ale díky jiné rychlosti
        # se chová jinak. Později mu můžeme přidat třeba kličkování.
        dx = self.target.rect.centerx - self.rect.centerx
        dy = self.target.rect.centery - self.rect.centery
        vzdalenost = math.hypot(dx, dy) 
        
        if vzdalenost > 0:
            self.rect.x += int((dx / vzdalenost) * self.speed)
            self.rect.y += int((dy / vzdalenost) * self.speed)