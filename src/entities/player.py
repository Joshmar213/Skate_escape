
import pygame
from settings import *

class Skater(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50)) # Placeholder
        self.image.fill('red')
        self.rect = self.image.get_rect(topleft=(100, 400))
        self.velocity_y = 0
        
    def input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and self.rect.bottom >= 400: # Lógica simple de suelo
            self.jump()

    def jump(self):
        self.velocity_y = JUMP_FORCE

    def apply_gravity(self):
        self.velocity_y += GRAVITY
        self.rect.y += self.velocity_y
        
    def update(self):
        self.input()
        self.apply_gravity()