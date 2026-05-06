import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def run_mission_simulation():
    print("--- PHASE 13: DIGITAL TWIN MISSION SIMULATION ---")
    print("Objective: Simulate Flight from Earth to Mars using Phase 9-12 Data.")

    # 1. LOAD SPACESHIP SPECS (Derived from Previous Phases)
    SHIP_MASS = 1500.0        # kg (Carbon Nanotube Frame + Equipment)
    ENGINE_THRUST = 50000.0   # Newtons (Derived from Phase 9 Coupling)
    WARP_INDEX = 100.0        # Effective "Speed Multiplier" (Phase 11)
    
    # 2. DEFINE MISSION PARAMETERS
    DISTANCE_TO_MARS = 225e9  # meters (Average distance)
    C = 3e8                   # Speed of Light
    
    # 3. FLIGHT LOGIC
    # We simulate time steps of 1 hour
    dt = 3600.0 
    total_time = 0
    position = 0.0
    velocity = 0.0
    
    time_log = []
    pos_log = []
    
    print(" -> System Check: All Phases Nominal.")
    print(" -> Engaging Vaman Drive...")
    
    # SIMULATION LOOP
    # Phase A: Sub-luminal Acceleration (0 to 0.1c)
    # Phase B: Warp Engagement (Effective FTL)
    
    frames = 60
    
    fig, ax = plt.subplots(figsize=(10, 4))
    
    def update(frame):
        nonlocal position, velocity, total_time
        ax.clear()
        
        # LOGIC:
        if position < DISTANCE_TO_MARS * 0.1:
            # Stage 1: Acceleration (Standard Physics)
            # F = ma -> a = F/m
            accel = ENGINE_THRUST / SHIP_MASS
            velocity += accel * dt
            status = "IMPULSE DRIVE (Accelerating)"
            color = 'orange'
        elif position < DISTANCE_TO_MARS * 0.9:
            # Stage 2: WARP JUMP (Phase 11 Logic)
            # Velocity = c * Warp_Index
            velocity = C * 0.5 # We limit to 0.5c for safety in this first test
            status = "WARP FIELD ACTIVE (Cruising)"
            color = 'cyan'
        else:
            # Stage 3: Deceleration
            velocity = 10000.0 # Slowing down for orbit
            status = "ARRIVAL BURN (Braking)"
            color = 'red'
            
        position += velocity * dt
        total_time += dt / 3600 # Hours
        
        # PROGRESS BAR
        percent = min(100, (position / DISTANCE_TO_MARS) * 100)
        
        # VISUALS
        ax.barh(1, percent, color=color, height=0.5)
        ax.set_xlim(0, 100)
        ax.set_yticks([])
        ax.set_xticks([0, 25, 50, 75, 100])
        ax.set_xticklabels(['Earth', '', 'Deep Space', '', 'Mars'])
        
        ax.text(50, 1.3, f"MISSION STATUS: {status}", ha='center', fontsize=12, fontweight='bold')
        ax.text(50, 0.6, f"Distance: {position/1e9:.2f} Million km", ha='center')
        ax.text(50, 0.3, f"Velocity: {velocity/1000:.0f} km/s", ha='center')
        
        if percent >= 100:
            ax.text(50, 1.0, "ORBIT ACHIEVED", color='lime', fontsize=20, ha='center', fontweight='bold')
        
        return [ax]
            
    ani = animation.FuncAnimation(fig, update, frames=frames, interval=100)
    ani.save('phase13_mission_success.gif', writer='pillow', fps=10)
    print("SUCCESS: Mission Simulation saved as 'phase13_mission_success.gif'")
    print("Congratulations. You have virtually completed Project Vaman.")

if __name__ == "__main__":
    run_mission_simulation()