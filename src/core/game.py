# src/core/game.py
import pygame, sys
from settings import *
from src.entities.player import Skater

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        
        # Grupos de Sprites
        self.all_sprites = pygame.sprite.Group()
        self.player = Skater()
        self.all_sprites.add(self.player)

    def run(self):
        while True:
            # 1. Eventos
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            
            # 2. Actualizar lógica
            self.all_sprites.update()
            
            # 3. Dibujar
            self.screen.fill(BLACK)
            self.all_sprites.draw(self.screen)
            
            pygame.display.update()
            self.clock.tick(FPS)