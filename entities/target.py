import pygame
import math
import random
from config import *

class Target:
    def __init__(self):
        self.x = WIDTH // 2 + random.uniform(-200, 200)
        self.y = HEIGHT // 2 + random.uniform(-200, 200)
        self.angle = random.uniform(0, 2 * math.pi)
        
        # Flight Physics
        self.base_speed = 350.0 
        self.max_turn_rate = 3.0
        
        self.target_angle = self.angle
        self.flare_cooldown = 0.0
        self.state = "CRUISE"

    def update(self, dt, missiles):
        self.flare_cooldown -= dt
        deployed_flare = False
        
        # --- 1. SENSE THE ENVIRONMENT ---
        closest_missile = None
        min_dist = float('inf')
        
        for m in missiles:
            dist = math.hypot(m.x - self.x, m.y - self.y)
            if dist < min_dist:
                min_dist = dist
                closest_missile = m

        # --- 2. THE POLICY (Decision Making) ---
        if closest_missile and min_dist < 450:
            self.state = "EVADE"
            
            angle_to_missile = math.atan2(closest_missile.y - self.y, closest_missile.x - self.x)

            evade_left = angle_to_missile + (math.pi / 2)
            evade_right = angle_to_missile - (math.pi / 2)
            
            diff_left = abs((evade_left - self.angle + math.pi) % (2 * math.pi) - math.pi)
            diff_right = abs((evade_right - self.angle + math.pi) % (2 * math.pi) - math.pi)
            
            self.target_angle = evade_left if diff_left < diff_right else evade_right
            
            # Boost turn rate under pressure
            current_turn_rate = self.max_turn_rate * 1.5 
            current_speed = self.base_speed * 1.3 # Afterburners!

            # Deploy flare if critically close
            if min_dist < 150 and self.flare_cooldown <= 0:
                deployed_flare = True
                self.flare_cooldown = 3.0
                # Hard snap to break the lock when the flare drops
                self.target_angle += math.pi / 2 
                current_turn_rate = self.max_turn_rate * 3.0

        else:
            self.state = "CRUISE"
            current_speed = self.base_speed
            current_turn_rate = self.max_turn_rate * 0.5 

            margin = 150
            if self.x < margin or self.x > WIDTH - margin or self.y < margin or self.y > HEIGHT - margin:
                self.target_angle = math.atan2(HEIGHT//2 - self.y, WIDTH//2 - self.x)
            else:
                self.target_angle = self.angle

        # --- 3. APPLY SMOOTH KINEMATICS ---
        # Calculate the shortest rotational distance to the target angle
        angle_diff = (self.target_angle - self.angle + math.pi) % (2 * math.pi) - math.pi
        
        # Smoothly rotate towards the target angle without jittering
        if abs(angle_diff) < current_turn_rate * dt:
            self.angle = self.target_angle
        else:
            self.angle += math.copysign(current_turn_rate * dt, angle_diff)

        # Move forward
        self.x += math.cos(self.angle) * current_speed * dt
        self.y += math.sin(self.angle) * current_speed * dt
        
        return deployed_flare

    def draw(self, surface):
        color = (255, 150, 0) if self.state == "EVADE" else TARGET_COLOR
        p1 = (self.x + math.cos(self.angle) * 12, self.y + math.sin(self.angle) * 12)
        p2 = (self.x + math.cos(self.angle + 2.5) * 10, self.y + math.sin(self.angle + 2.5) * 10)
        p3 = (self.x + math.cos(self.angle - 2.5) * 10, self.y + math.sin(self.angle - 2.5) * 10)
        pygame.draw.polygon(surface, color, [p1, p2, p3], 2)
        
        if SHOW_DEBUG:
            end_x = self.x + math.cos(self.angle) * 30
            end_y = self.y + math.sin(self.angle) * 30
            pygame.draw.line(surface, color, (int(self.x), int(self.y)), (int(end_x), int(end_y)), 1)