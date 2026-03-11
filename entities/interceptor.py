# entities/interceptor.py
import math
import pygame
from config import *

class Interceptor:
    def __init__(self, start_x, start_y):
        self.x = start_x
        self.y = start_y
        self.speed = MISSILE_SPEED
        self.angle = -math.pi / 2 
        
        self.N = 4.0 
        self.prev_los_angle = None
        self.active = True
        self.trail = []

    def update(self, dt, target_x, target_y):
        if not self.active: return False

        dx = target_x - self.x
        dy = target_y - self.y
        dist = math.hypot(dx, dy)

        if dist < BLAST_RADIUS:
            self.active = False
            return True 

        los_angle = math.atan2(dy, dx)

        if self.prev_los_angle is not None:
            los_rate = (los_angle - self.prev_los_angle + math.pi) % (2 * math.pi) - math.pi
            los_rate /= dt

            # ProNav Equation
            turn_rate = self.N * los_rate
            
            # --- MISSILE AGILITY LIMIT ---
            # The missile can only turn a maximum of 3.5 radians per second!
            # If the drone breaks harder than this, the missile will overshoot.
            max_turn = 9
            turn_rate = max(-max_turn, min(max_turn, turn_rate))

            self.angle += turn_rate * dt

        self.prev_los_angle = los_angle

        self.x += math.cos(self.angle) * self.speed * dt
        self.y += math.sin(self.angle) * self.speed * dt

        self.trail.append((self.x, self.y))
        if len(self.trail) > 15:
            self.trail.pop(0)

        return False

    def draw(self, surface):
        if not self.active: return
        
        if len(self.trail) > 1:
            pygame.draw.lines(surface, (200, 200, 200), False, self.trail, 2)
            
        end_x = self.x + math.cos(self.angle) * 15
        end_y = self.y + math.sin(self.angle) * 15
        pygame.draw.line(surface, MISSILE_COLOR, (int(self.x), int(self.y)), (int(end_x), int(end_y)), 3)