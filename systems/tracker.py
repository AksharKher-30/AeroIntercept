import numpy as np

class KalmanTracker:
    def __init__(self, start_x, start_y, dt):
        # State Vector: [X Position, Y Position, X Velocity, Y Velocity]
        self.x = np.array([[start_x], [start_y], [0.0], [0.0]])
        
        # Transition Matrix (The Physics Engine: Position = Pos + Velocity * dt)
        self.F = np.array([[1, 0, dt,  0],
                           [0, 1,  0, dt],
                           [0, 0,  1,  0],
                           [0, 0,  0,  1]])
                           
        # Measurement Matrix (The radar only gives us X and Y position, not velocity)
        self.H = np.array([[1, 0, 0, 0],
                           [0, 1, 0, 0]])
                           
        # Covariance Matrix (How uncertain we are about the target's state)
        self.P = np.eye(4) * 500.0
        
        # Measurement Noise (How much we distrust the radar)
        self.R = np.eye(2) * 50.0
        
        # Process Noise (How much we expect the drone to violently change direction)
        # Because our drone does High-G evasions, we need a high process noise
        self.Q = np.eye(4) * 200.0

    def update(self, measurement):
        """Runs the Predict & Update cycle using the noisy radar ping."""
        # --- 1. PREDICT ---
        # Predict where the drone is based on its last known velocity
        self.x = self.F @ self.x
        self.P = self.F @ self.P @ self.F.T + self.Q
        
        # --- 2. UPDATE ---
        z = np.array([[measurement[0]], [measurement[1]]])
        
        # Calculate the Kalman Gain (Do we trust our prediction more, or the radar more?)
        S = self.H @ self.P @ self.H.T + self.R
        K = self.P @ self.H.T @ np.linalg.inv(S)
        
        # Correct our state estimation
        y = z - self.H @ self.x
        self.x = self.x + K @ y
        
        # Update uncertainty
        self.P = (np.eye(4) - K @ self.H) @ self.P

    def get_estimate(self):
        """Returns the smoothed X, Y coordinates and the Velocity X, Y."""
        return float(self.x[0,0]), float(self.x[1,0]), float(self.x[2,0]), float(self.x[3,0])

    def predict_future_path(self, seconds=1.0):
        """Extrapolates where the drone will be in the future."""
        fut_x = self.x[0,0] + self.x[2,0] * seconds
        fut_y = self.x[1,0] + self.x[3,0] * seconds
        return (float(fut_x), float(fut_y))