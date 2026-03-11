# ui/hud.py
import pygame
import math
from config import *

class MilitaryHUD:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.font_large = pygame.font.SysFont("courier", 24, bold=True)
        self.font_small = pygame.font.SysFont("courier", 14)

    def draw_grid(self, surface):
        """Draws a tactical radar grid."""
        cell_size = 100
        for x in range(0, self.width, cell_size):
            pygame.draw.line(surface, GRID_COLOR, (x, 0), (x, self.height), 1)
        for y in range(0, self.height, cell_size):
            pygame.draw.line(surface, GRID_COLOR, (0, y), (self.width, y), 1)
            
        # Draw central crosshairs
        pygame.draw.line(surface, GRID_COLOR, (self.width//2, 0), (self.width//2, self.height), 2)
        pygame.draw.line(surface, GRID_COLOR, (0, self.height//2), (self.width, self.height//2), 2)

    def draw_telemetry(self, surface, target_x, target_y, target_state, missiles):
        """Draws live text data on the screen."""
        # System Status
        status_text = "SYSTEM: ACTIVE [TRACKING]" if target_state == "CRUISE" else "SYSTEM: ACTIVE [EVASIVE TARGET]"
        color = TEXT_COLOR if target_state == "CRUISE" else (255, 150, 0)
        surface.blit(self.font_large.render(status_text, True, color), (20, 20))

        # Target Coordinates
        coord_text = f"TGT POS: {int(target_x)}x, {int(target_y)}y"
        surface.blit(self.font_small.render(coord_text, True, TEXT_COLOR), (20, 50))

        # Missile Telemetry
        if missiles:
            m = missiles[0]
            dist = math.hypot(m.x - target_x, m.y - target_y)
            
            # Closing Velocity (Vc) = Missile Speed - Target Speed (Simplified for HUD)
            # We display it in "Knots" to look cool
            closing_vel = MISSILE_SPEED * 1.5 
            
            surface.blit(self.font_large.render("MISSILE INBOUND", True, (255, 50, 50)), (20, 90))
            surface.blit(self.font_small.render(f"DIST TO TGT: {int(dist)}m", True, TEXT_COLOR), (20, 120))
            surface.blit(self.font_small.render(f"CLOSING VEL: {int(closing_vel)} kts", True, TEXT_COLOR), (20, 140))
        else:
            surface.blit(self.font_small.render("ORDNANCE: READY (PRESS SPACE)", True, TEXT_COLOR), (20, 90))

    def draw_lock_box(self, surface, x, y):
        """Draws a cool tactical crosshair instead of a plain box."""
        size = 20
        # Draw corner brackets
        pygame.draw.line(surface, TRACK_COLOR, (x - size, y - size), (x - size + 10, y - size), 2)
        pygame.draw.line(surface, TRACK_COLOR, (x - size, y - size), (x - size, y - size + 10), 2)
        
        pygame.draw.line(surface, TRACK_COLOR, (x + size, y - size), (x + size - 10, y - size), 2)
        pygame.draw.line(surface, TRACK_COLOR, (x + size, y - size), (x + size, y - size + 10), 2)
        
        pygame.draw.line(surface, TRACK_COLOR, (x - size, y + size), (x - size + 10, y + size), 2)
        pygame.draw.line(surface, TRACK_COLOR, (x - size, y + size), (x - size, y + size - 10), 2)
        
        pygame.draw.line(surface, TRACK_COLOR, (x + size, y + size), (x + size - 10, y + size), 2)
        pygame.draw.line(surface, TRACK_COLOR, (x + size, y + size), (x + size, y + size - 10), 2)