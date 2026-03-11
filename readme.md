# AeroIntercept: Autonomous Aerial Tracking & Interception Simulation

A Python-based "Software-in-the-Loop" (SITL) 2D physics simulation demonstrating military-grade aerospace tracking, guidance laws, and adversarial AI countermeasures. 

This project simulates a fully autonomous dogfight. It features a radar system that injects mathematical noise, a probabilistic AI filter to clean the sensor data, a missile governed by real-world guidance physics, and an adversarial drone that actively learns and evades using optimal flight tactics and thermal countermeasures.

## Core AI & Systems Architecture

This project is divided into three highly decoupled subsystems to mirror real-world autonomous defense architectures:

### 1. Perception Layer (Probabilistic AI)
Real-world sensors (radar, cameras) are inherently noisy. If a missile follows raw sensor data, it will shake itself apart. 
* **Gaussian Radar Noise:** The environment intentionally corrupts the target's true $(x, y)$ coordinates to simulate atmospheric interference.
* **Kalman Filter (State Estimation):** We leverage a **Kalman Filter**—a foundational machine learning algorithm used in autonomous driving and aerospace—to ingest the noisy radar pings. Using matrix math (`numpy`), the AI predicts the target's future state based on constant-velocity physics, updates it with the noisy measurement, and outputs a smoothed, highly accurate tracking lock.

### 2. Guidance System (Kinematic Physics)
The interceptor does not simply fly toward the target's current coordinates (which results in an infinite tail-chase). 
* **Proportional Navigation (ProNav):** The missile utilizes the exact guidance law used by the AIM-9 Sidewinder. It measures the Line-Of-Sight (LOS) rate to the target and steers mathematically *ahead* of the target to force a mid-air collision. 
* **Formula:** $\dot{\gamma} = N \cdot \dot{\lambda}$ (Command Turn Rate = Navigation Constant $\times$ Line-of-Sight Angle Rate).

### 3. Adversarial AI (Agentic Evasion Policy)
To prevent the simulation from being a static shooting gallery, the target acts as an autonomous agent simulating an optimal Reinforcement Learning (RL) policy.
* **Orthogonal Notching:** The drone actively monitors the environment state. When a missile crosses the threat threshold, the drone calculates the missile's trajectory vector and smoothly banks exactly 90 degrees perpendicular to it. This "Beaming" maneuver forces the missile to bleed kinetic energy and maximizes the chance of an overshoot.
* **Thermal Countermeasures (Flares):** If a missile enters the critical kill-radius, the drone deploys a thermal flare and snaps into a high-G break. The missile's seeker head dynamically evaluates heat signatures, often falling for the spoofed flare, allowing the drone to escape.

## Technical Stack
* **Python 3.10+**
* **PyGame:** Used as the high-speed 2D rendering and physics engine (operating on Delta Time for accurate kinematics).
* **NumPy:** Handles the high-performance matrix operations required for the Kalman Filter prediction/update loops.
* **PyYAML:** Drives the configuration engine, allowing hot-swapping of physics variables without altering the codebase.

## Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/yourusername/AeroIntercept.git](https://github.com/yourusername/AeroIntercept.git)
   cd AeroIntercept
   ```
2. **Install dependencies:**
    ```bash
    pip install pygame numpy pyyaml
    ```
3. **Run the Simulation:**
    ```bash
    python main.py
    ```
    **Controls:** Press **[SPACEBAR]** to launch an interceptor. Press **[R]** to reset the scenario.

## Configuration (config.yaml)
The entire physics engine is decoupled from the logic. You can tweak the simulation's difficulty, speeds, and UI via **config.yaml**.

* Set **show_debug_math: true** to reveal the invisible radar noise, Kalman velocity vectors, and raw targeting geometry.

## Feedback & Contributions

If you found this project helpful, interesting, or if you're working on something similar in the aerospace/ML space, I'd love to connect! 

This is an actively evolving sandbox. If you spot an issue with the kinematics, have an idea for a more advanced Reinforcement Learning evasion policy, or want to add a new countermeasure, your input is highly encouraged.

* **Found a bug or have a suggestion?** Please open an [Issue] to discuss it or leave a review.
* **Want to add a feature?** Feel free to fork the repository and submit a [Pull Request]! 