import yaml

with open('config.yaml', 'r') as file:
    cfg = yaml.safe_load(file)

WIDTH = cfg['display']['width']
HEIGHT = cfg['display']['height']
FPS = cfg['display']['fps']
SHOW_DEBUG = cfg['display']['show_debug_math']

BG_COLOR = tuple(cfg['colors']['bg'])
GRID_COLOR = tuple(cfg['colors']['grid'])
TARGET_COLOR = tuple(cfg['colors']['target'])
TRACK_COLOR = tuple(cfg['colors']['lock'])
MISSILE_COLOR = tuple(cfg['colors']['missile'])
EXPLOSION_COLOR = tuple(cfg['colors']['explosion'])
FLARE_COLOR = tuple(cfg['colors']['flare'])
TEXT_COLOR = tuple(cfg['colors']['text_color'])

RADAR_NOISE = float(cfg['physics']['radar_noise'])
MISSILE_SPEED = float(cfg['physics']['missile_speed'])
BLAST_RADIUS = int(cfg['physics']['blast_radius'])