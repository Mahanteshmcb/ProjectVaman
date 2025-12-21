import pandas as pd
import matplotlib.pyplot as plt

def generate_drill_template():
    print("Generating 1:1 Scale Drilling Template...")
    
    try:
        df = pd.read_csv("warp_drive_blueprint.csv")
    except:
        print("Error: Blueprint not found.")
        return

    # Slice the Ring
    ring = df[(df['z'] > -0.2) & (df['z'] < 0.2)].copy()
    
    # Scale: The code assumed 5.0 scale factor for 10mm transducers
    # Let's ensure the spacing is correct for 10mm parts.
    # Real transducers are ~10mm diameter.
    # We plot this to be printed on A4 paper.
    
    scale = 5.0 
    x_cm = ring['x'].values * scale
    y_cm = ring['y'].values * scale
    
    plt.figure(figsize=(8.27, 11.69)) # A4 Paper Size in inches
    
    # Plot Holes
    plt.scatter(x_cm, y_cm, s=150, facecolors='none', edgecolors='black', linewidth=1)
    plt.scatter(0, 0, marker='+', c='red', s=50, label='Center')
    
    for i in range(len(ring)):
        plt.text(x_cm[i], y_cm[i], str(i), fontsize=6, ha='center', va='center')
    
    plt.title("Project Vaman: Drilling Template (Check Scale!)")
    plt.axis('equal')
    plt.grid(True, which='both', linestyle='--', linewidth=0.5)
    plt.xlabel("cm")
    plt.ylabel("cm")
    
    plt.savefig("drill_template.pdf")
    print("SUCCESS: Saved 'drill_template.pdf'.")
    print("Print this at 100% Scale. Measure the holes to ensure they are ~10mm.")

if __name__ == "__main__":
    generate_drill_template()