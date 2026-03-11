import pygame
import sys
import math
from config import *
from entities.target import Target
from entities.interceptor import Interceptor
from entities.flare import Flare
from systems.radar import Radar
from systems.tracker import KalmanTracker
from ui.hud import MilitaryHUD

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("AeroIntercept - Advanced Systems")
    clock = pygame.time.Clock()

    hud = MilitaryHUD(WIDTH, HEIGHT)
    enemy = Target()
    radar = Radar()
    dt = 1.0 / FPS
    tracker = KalmanTracker(enemy.x, enemy.y, dt)
    radar_history = []
    
    missiles = []
    flares = []
    explosions = []
    explosion_timers = []

    running = True
    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r: 
                    enemy = Target()
                    tracker = KalmanTracker(enemy.x, enemy.y, dt)
                    radar_history.clear()
                    missiles.clear()
                    flares.clear()
                    explosions.clear()
                    explosion_timers.clear()
                if event.key == pygame.K_SPACE: 
                    missiles.append(Interceptor(WIDTH // 2, HEIGHT))

        # --- 1. TARGET & COUNTERMEASURES ---
        deployed_flare = enemy.update(dt, missiles)
        if deployed_flare:
            flares.append(Flare(enemy.x, enemy.y, enemy.angle))

        for flare in flares: flare.update(dt)
        flares = [f for f in flares if f.active]

        # --- 2. RADAR PIPELINE ---
        noisy_ping = radar.ping(enemy)
        radar_history.append(noisy_ping)
        if len(radar_history) > 30: radar_history.pop(0)
            
        tracker.update(noisy_ping)
        est_x, est_y, vel_x, vel_y = tracker.get_estimate()

        # --- 3. MISSILE GUIDANCE ---
        for missile in missiles[:]:
            aim_x, aim_y = est_x, est_y
            
            for flare in flares:
                if math.hypot(flare.x - missile.x, flare.y - missile.y) < 250:
                    aim_x, aim_y = flare.x, flare.y
                    break 

            if missile.update(dt, aim_x, aim_y):
                # Detonation!
                explosions.append((int(missile.x), int(missile.y)))
                explosion_timers.append(1.0)
                missiles.remove(missile)
                
                if math.hypot(enemy.x - missile.x, enemy.y - missile.y) <= BLAST_RADIUS + 10:
                    enemy = Target()
                    tracker = KalmanTracker(enemy.x, enemy.y, dt)
                    radar_history.clear()
                    flares.clear()
                else:
                    for f in flares:
                        if math.hypot(f.x - missile.x, f.y - missile.y) <= BLAST_RADIUS + 10:
                            f.active = False
                            
            elif missile.x < -500 or missile.x > WIDTH+500 or missile.y < -500 or missile.y > HEIGHT+500:
                missiles.remove(missile)

        # Update Explosion Animations
        for i in reversed(range(len(explosion_timers))):
            explosion_timers[i] -= dt
            if explosion_timers[i] <= 0:
                explosions.pop(i)
                explosion_timers.pop(i)

        # --- 4. RENDER UI & SCENE ---
        screen.fill(BG_COLOR)
        hud.draw_grid(screen)
        
        # Only draw the raw noisy data if we are in Debug Mode
        if SHOW_DEBUG:
            for i, ping in enumerate(radar_history):
                alpha = int(255 * (i / len(radar_history)))
                pygame.draw.circle(screen, (*RADAR_COLOR, alpha), (int(ping[0]), int(ping[1])), 2)
            pygame.draw.line(screen, TRACK_COLOR, (int(est_x), int(est_y)), (int(est_x + vel_x*0.5), int(est_y + vel_y*0.5)), 1)

        for flare in flares: flare.draw(screen)
        enemy.draw(screen)
        
        # Draw the sleek tactical lock box based on smoothed Kalman data
        hud.draw_lock_box(screen, int(est_x), int(est_y))

        for missile in missiles: missile.draw(screen)

        # Draw Fading Explosions
        for exp, timer in zip(explosions, explosion_timers):
            radius = int(BLAST_RADIUS * (1.5 - timer))
            pygame.draw.circle(screen, EXPLOSION_COLOR, exp, radius, max(1, int(5 * timer)))
            pygame.draw.circle(screen, (255, 255, 255), exp, max(1, int(15 * timer)))

        hud.draw_telemetry(screen, est_x, est_y, enemy.state, missiles)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()