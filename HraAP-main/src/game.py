import pygame
import sys
import random
from src.config import WIDTH, HEIGHT, FPS, BLACK, WHITE

# Importy našich herních entit
from src.entities.player import Player
from src.entities.enemy import Zombie, Sprinter
from src.entities.projectile import Projectile

class Game:
    def __init__(self):
        """Inicializace hry a nastavení základních prvků."""
        pygame.init()
        
        # NASTAVENÍ OKNA: Přidány vlajky RESIZABLE (povolí čtvereček vpravo nahoře) 
        # a SCALED (automaticky roztáhne hru podle velikosti okna)
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE | pygame.SCALED)
        
        pygame.display.set_caption("Top-Down Shooter")
        self.clock = pygame.time.Clock()
        
        self.state = "MENU" # Možné stavy: MENU, PLAYING, PAUSED
        self.running = True
        self.is_fullscreen = False 

        # --- SKUPINY SPRITŮ ---
        self.all_sprites = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()

        # --- VYTVOŘENÍ HRÁČE ---
        self.player = Player(WIDTH // 2, HEIGHT // 2)
        self.all_sprites.add(self.player)

        # --- ČASOVAČ PRO SPAWNOVÁNÍ NEPŘÁTEL ---
        self.SPAWN_ENEMY_EVENT = pygame.USEREVENT + 1
        pygame.time.set_timer(self.SPAWN_ENEMY_EVENT, 1500) 

    def run(self):
        """Hlavní herní smyčka."""
        while self.running:
            self.events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
            
        pygame.quit()
        sys.exit()

    def events(self):
        """Zpracování všech vstupů (klávesnice, myš, časovače)."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if event.type == pygame.KEYDOWN:
                # Přepínání Fullscreenu (F11) - upraveno, aby zachovalo škálování
                if event.key == pygame.K_F11:
                    self.is_fullscreen = not self.is_fullscreen
                    if self.is_fullscreen:
                        self.screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN | pygame.SCALED)
                    else:
                        self.screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE | pygame.SCALED)
                
                # Logika přepínání herních stavů
                if self.state == "MENU" and event.key == pygame.K_RETURN:
                    self.state = "PLAYING"
                elif self.state == "PLAYING" and event.key == pygame.K_ESCAPE:
                    self.state = "PAUSED"
                elif self.state == "PAUSED" and event.key == pygame.K_ESCAPE:
                    self.state = "PLAYING"

            # --- STŘELBA (Kliknutí levým tlačítkem myši) ---
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.state == "PLAYING":
                    mouse_x, mouse_y = pygame.mouse.get_pos()
                    bullet = Projectile(self.player.rect.centerx, self.player.rect.centery, mouse_x, mouse_y)
                    self.bullets.add(bullet)
                    self.all_sprites.add(bullet)

            # --- SPAWNOVÁNÍ NEPŘÁTEL ---
            if event.type == self.SPAWN_ENEMY_EVENT:
                if self.state == "PLAYING":
                    spawn_x = random.randint(0, WIDTH)
                    spawn_y = -50 
                    
                    if random.random() < 0.7:
                        new_enemy = Zombie(spawn_x, spawn_y, self.player)
                    else:
                        new_enemy = Sprinter(spawn_x, spawn_y, self.player)
                        
                    self.enemies.add(new_enemy)
                    self.all_sprites.add(new_enemy)

    def update(self):
        """Aktualizace logiky pouze pokud hra běží."""
        if self.state == "PLAYING":
            self.all_sprites.update()
            
            # Kolize: Střela vs Nepřítel
            pygame.sprite.groupcollide(self.bullets, self.enemies, True, True)

    def draw(self):
        """Vykreslení všeho na obrazovku."""
        self.screen.fill(BLACK)
        
        font = pygame.font.SysFont(None, 48)
        
        if self.state == "MENU":
            text = font.render("HLAVNI MENU - Stiskni ENTER", True, WHITE)
            self.screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2))
            
        elif self.state == "PLAYING":
            self.all_sprites.draw(self.screen)
            
        elif self.state == "PAUSED":
            text = font.render("PAUZA - Stiskni ESC pro navrat", True, WHITE)
            self.screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2))

        pygame.display.flip()