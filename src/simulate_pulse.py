import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def simulate_pulse_mode():
    print("--- VIRTUAL PROTOTYPE: PULSED FIELD STABILITY TEST ---")
    
    # 1. Load Hardware Map
    try:
        df = pd.read_csv("warp_drive_blueprint.csv")
    except:
        print("Error: Blueprint not found.")
        return

    ring = df[(df['z'] > -0.2) & (df['z'] < 0.2)].copy()
    scale = 5.0 
    emitters_x = ring['x'].values * scale
    emitters_y = ring['y'].values * scale
    
    # 2. Physics Constants
    freq = 40000 
    wavelength = 34300 / freq 
    k = 2 * np.pi / wavelength 
    
    # 3. Grid Setup (Zoomed in on the Center Trap)
    grid_res = 100
    limit = 1.0 # Look at just the central 2cm
    x = np.linspace(-limit, limit, grid_res)
    y = np.linspace(-limit, limit, grid_res)
    X, Y = np.meshgrid(x, y)
    
    # 4. PULSE LOGIC SETUP
    # We will simulate 10 Time Steps.
    # ON: Steps 0, 1, 2
    # OFF: Steps 3, 4, 5 (The "Coast" Phase)
    # ON: Steps 6, 7, 8
    
    print(f"Simulating Pulsed Vortex Field (Duty Cycle: 50%)...")
    
    fig, ax = plt.subplots(figsize=(6, 5))
    
    def update(frame):
        ax.clear()
        
        # Duty Cycle Logic: ON for first 5 frames, OFF for next 5 (slower blink for viz)
        is_on = (frame % 10) < 5 
        
        if is_on:
            status = "ON (Power Active)"
            power_factor = 1.0
        else:
            status = "OFF (Coasting)"
            power_factor = 0.0 # Engine Off
            
            # RESIDUAL FIELD LOGIC:
            # In real space, the field doesn't vanish instantly; it decays.
            # We simulate a "Ringdown" effect (Echo).
            # If we turn off, field decays by 20% per frame.
            decay = (frame % 5) + 1
            power_factor = 1.0 / (decay * 2) 
        
        # Calculate Pressure Field
        total_pressure = np.zeros_like(X, dtype=np.complex128)
        
        for ex, ey in zip(emitters_x, emitters_y):
            d_grid = np.sqrt((X - ex)**2 + (Y - ey)**2)
            dist_to_center = np.sqrt(ex**2 + ey**2)
            angle_to_center = np.arctan2(ey, ex)
            
            # Vortex Phase (m=1)
            required_phase = -k * dist_to_center + 1.0 * angle_to_center
            
            # Wave Equation with Power Factor
            wave = power_factor * (1 / (d_grid + 0.1)) * np.exp(1j * (k * d_grid + required_phase))
            total_pressure += wave

        amplitude = np.abs(total_pressure)
        
        # Plot
        c = ax.contourf(X, Y, amplitude, levels=50, cmap='inferno', vmin=0, vmax=30)
        ax.set_title(f"Engine Status: {status}")
        ax.scatter(0, 0, c='cyan', marker='+', s=100, label='Pilot')
        return c,

    ani = FuncAnimation(fig, update, frames=20, interval=200)
    
    print("Generating Animation 'pulse_test.gif'...")
    ani.save('pulse_test.gif', writer='pillow', fps=5)
    print("SUCCESS: Saved 'pulse_test.gif'.")
    print("Open the GIF. Does the Central Blue Hole stay open when Status is OFF?")

if __name__ == "__main__":
    simulate_pulse_mode()