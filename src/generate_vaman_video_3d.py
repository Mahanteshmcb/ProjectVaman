#!/usr/bin/env python3
"""
PROJECT VAMAN: 3D Animated Video Generation Script
Generates a professional visualization of the warp drive field using 3D rendering
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.animation as animation
from pathlib import Path
import subprocess
import shutil
import warnings
warnings.filterwarnings('ignore')

def generate_warp_field_frame(frame_num, total_frames):
    """Generate a 3D warp field visualization for a given frame"""
    progress = frame_num / total_frames
    
    fig = plt.figure(figsize=(14, 9), dpi=90)
    fig.patch.set_facecolor('#0a0e1c')
    
    ax = fig.add_subplot(111, projection='3d')
    ax.set_facecolor('#0a0e1c')
    
    # Create spatial grid
    x = np.linspace(-2, 2, 25)
    y = np.linspace(-2, 2, 25)
    z = np.linspace(-3, 3, 25)
    
    X, Y, Z = np.meshgrid(x, y, z)
    
    # Lentz metric field: creates the warp bubble
    # Field strength varies with animation progress
    field_strength = 0.3 + 0.7 * np.sin(progress * np.pi)
    bubble_position = -2 + progress * 4  # Moves from left to right
    
    # Calculate metric expansion (warp field magnitude)
    r_bubble = np.sqrt((X - bubble_position)**2 + Y**2 + Z**2)
    
    # Smooth step function for warp bubble boundary
    metric = field_strength * np.exp(-(r_bubble**2) / 0.5)
    
    # Visualization: Show scalar field with color
    # Only plot slice through z=0 for clarity
    z_idx = 12  # Middle layer
    
    scatter = ax.scatter(
        X[:, :, z_idx].flatten(),
        Y[:, :, z_idx].flatten(),
        Z[:, :, z_idx].flatten(),
        c=metric[:, :, z_idx].flatten(),
        cmap='plasma',
        s=100,
        alpha=0.6,
        edgecolors='cyan',
        linewidths=0.5
    )
    
    # Add field contour lines
    for energy_level in [0.1, 0.3, 0.5]:
        contour_points = np.where(np.abs(metric[:, :, z_idx] - energy_level) < 0.05)
        if len(contour_points[0]) > 0:
            ax.scatter(
                X[contour_points[0], contour_points[1], z_idx],
                Y[contour_points[0], contour_points[1], z_idx],
                Z[contour_points[0], contour_points[1], z_idx],
                c='lime',
                s=50,
                alpha=0.3
            )
    
    # Add spacecraft at origin
    ax.scatter([0], [0], [0], c='white', s=500, marker='D', edgecolors='cyan', linewidths=3, label='Spacecraft')
    
    # Styling
    ax.set_xlabel('X (meters)', color='white', fontsize=10)
    ax.set_ylabel('Y (meters)', color='white', fontsize=10)
    ax.set_zlabel('Z (meters)', color='white', fontsize=10)
    ax.tick_params(colors='white', labelsize=8)
    
    # Title with frame info
    phase = ['Initialization', 'Field Buildup', 'Warp Engagement', 'Cruise', 'Field Collapse'][min(4, int(progress * 5))]
    ax.set_title(f'PROJECT VAMAN: Lentz Warp Field Visualization\n{phase} | Frame {frame_num+1}/{total_frames}', 
                 color='white', fontsize=12, pad=20)
    
    # Add legend with project info
    textstr = 'Lentz Soliton Drive\nPositive-Energy Metric\n7-Mechanism Framework'
    ax.text2D(0.02, 0.98, textstr, transform=ax.transAxes, 
              fontsize=9, verticalalignment='top', color='cyan',
              bbox=dict(boxstyle='round', facecolor='#0a0e1c', alpha=0.8, edgecolor='cyan'))
    
    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    ax.set_zlim(-3, 3)
    ax.view_init(elev=20, azim=45 + progress * 360)  # Rotating view
    
    plt.tight_layout()
    return fig

def create_video_from_frames(frame_dir, output_video, fps=30):
    """Convert sequence of PNG frames to MP4 video using ffmpeg"""
    ffmpeg = shutil.which('ffmpeg')
    if not ffmpeg:
        raise RuntimeError('ffmpeg not found in PATH')
    
    cmd = [
        ffmpeg,
        '-y',
        '-framerate', str(fps),
        '-i', str(frame_dir / 'frame_%04d.png'),
        '-c:v', 'libx264',
        '-pix_fmt', 'yuv420p',
        '-crf', '16',  # Better quality
        str(output_video)
    ]
    
    print(f'Encoding video with ffmpeg...')
    subprocess.run(cmd, check=True, capture_output=True)

def main():
    root = Path('C:/Users/Mahantesh/DevelopmentProjects/Mahantesh')
    assets = root / 'public' / 'assets'
    assets.mkdir(parents=True, exist_ok=True)
    
    # Output paths
    frame_dir = assets / 'vaman_3d_frames'
    video_path = assets / 'project-vaman-new-demo.mp4'
    
    # Clean up old frames
    if frame_dir.exists():
        shutil.rmtree(frame_dir)
    frame_dir.mkdir(parents=True)
    
    # Render animation frames
    total_frames = 150  # 5 seconds at 30 fps
    fps = 30
    
    print(f'Generating {total_frames} 3D frames for warp field animation...')
    
    for frame_num in range(total_frames):
        if (frame_num + 1) % 30 == 0:
            print(f'  Rendering frame {frame_num + 1}/{total_frames}...')
        
        fig = generate_warp_field_frame(frame_num, total_frames)
        frame_path = frame_dir / f'frame_{frame_num:04d}.png'
        fig.savefig(frame_path, facecolor='#0a0e1c', edgecolor='none', dpi=90)
        plt.close(fig)
    
    print(f'Frames saved to {frame_dir}')
    
    # Convert frames to video
    print(f'Creating video: {video_path}')
    create_video_from_frames(frame_dir, video_path, fps=fps)
    
    # Verify output
    if video_path.exists():
        size_mb = video_path.stat().st_size / (1024 * 1024)
        print(f'SUCCESS: Video created - {video_path.name} ({size_mb:.1f} MB)')
    else:
        print(f'ERROR: Video creation failed')
    
    # Clean up frames
    print('Cleaning up temporary frames...')
    shutil.rmtree(frame_dir)

if __name__ == '__main__':
    main()
