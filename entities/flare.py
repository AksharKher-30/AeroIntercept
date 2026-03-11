import pygame
import math
import random
from config import *

class Flare:
    def __init__(self, x, y, drone_angle):
        self.x = x
        self.y = y
        self.angle = drone_angle + math.pi + random.uniform(-0.5, 0.5)
        self.speed = 60.0
        self.life = 3.0 # Burns for 3 seconds
        self.active = True

    def update(self, dt):
        self.life -= dt
        if self.life <= 0:
            self.active = False
            
        self.x += math.cos(self.angle) * self.speed * dt
        self.y += math.sin(self.angle) * self.speed * dt
        self.speed = max(0, self.speed - 20 * dt)

    def draw(self, surface):
        if not self.active: return
        radius = random.randint(3, 6)
        pygame.draw.circle(surface, FLARE_COLOR, (int(self.x), int(self.y)), radius)
        pygame.draw.circle(surface, EXPLOSION_COLOR, (int(self.x), int(self.y)), radius + 4, 1)