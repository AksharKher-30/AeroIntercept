import random
from config import *

class Radar:
    def __init__(self):
        self.noise_level = RADAR_NOISE

    def ping(self, target):
        """Simulates a radar pulse hitting the target and returning noisy data."""
        # Add random Gaussian noise to the true X and Y coordinates
        noisy_x = target.x + random.gauss(0, self.noise_level)
        noisy_y = target.y + random.gauss(0, self.noise_level)
        return (noisy_x, noisy_y)