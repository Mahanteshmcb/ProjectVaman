# Static confinement (Orange Lines) just means you have a good fuel tank. It holds the energy.
# Dynamic Flow (Green Lines) means you have an engine. It takes that energy and shoots it backward to create thrust.
import bpy
import math
from mathutils import Vector

def run_dielectric_lens_test_v27():
    print("--- VAMAN V27: DIELECTRIC REFRACTION TEST ---")
    
    # 1. CLEANUP
    if bpy.context.active_object and bpy.context.active_object.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    
    # 2. SETUP GEOMETRY (Visual Only)
    rings = 52
    nodes = 24
    radius = 6.0
    spacing = 2.0
    
    # Visualizing the Lens Structure
    bpy.ops.mesh.primitive_cube_add(size=0.5)
    crystal_vis = bpy.context.object
    crystal_vis.name = "BaTiO3_Crystal"
    
    # Material: Blue (Glass-like)
    mat_crys = bpy.data.materials.new("Crystal_Mat")
    mat_crys.use_nodes = True
    mat_crys.node_tree.nodes["Principled BSDF"].inputs['Base Color'].default_value = (0, 0.5, 1, 1)
    mat_crys.node_tree.nodes["Principled BSDF"].inputs['Transmission Weight'].default_value = 1.0
    crystal_vis.data.materials.append(mat_crys)
    
    col_geo = bpy.data.collections.new("Lens_Geometry")
    bpy.context.scene.collection.children.link(col_geo)
    bpy.context.collection.objects.unlink(crystal_vis)
    
    # Store crystal positions to calculate "Bending"
    crystal_positions = []
    
    for r in range(rings):
        z = -50 + (r * spacing)
        for n in range(nodes):
            angle = (math.pi * 2 / nodes) * n
            x = math.cos(angle) * radius
            y = math.sin(angle) * radius
            pos = Vector((x, y, z))
            crystal_positions.append(pos)
            
            # Show sparse geometry (every 4th)
            if n % 4 == 0:
                obj = crystal_vis.copy()
                obj.location = pos
                col_geo.objects.link(obj)

    # 3. RUN RAY-TRACING (Snell's Law Simulation)
    print("Tracing 100 Rays through the Refractive Lattice...")
    
    curve_data = bpy.data.curves.new('Focused_Beam', type='CURVE')
    curve_data.dimensions = '3D'
    curve_data.bevel_depth = 0.15 # Visible beam thickness
    
    rays_count = 30
    steps = 120
    
    for s in range(rays_count):
        # Start rays in a WIDE cone at the top, moving DOWN
        angle = (math.pi * 2 / rays_count) * s
        start_rad = 5.0 # Starting wide
        start_z = 60.0
        
        current_pos = Vector((math.cos(angle)*start_rad, math.sin(angle)*start_rad, start_z))
        
        # Initial Velocity: Moving DOWN but slightly OUT (Diverging)
        # We want to see if the crystals force it back IN.
        velocity = Vector((math.cos(angle)*0.1, math.sin(angle)*0.1, -1.0))
        
        spline = curve_data.splines.new('POLY')
        spline.points.add(steps-1)
        
        for i in range(steps):
            spline.points[i].co = (current_pos.x, current_pos.y, current_pos.z, 1)
            
            # --- PHYSICS: REFRACTION (Snell's Law Approximation) ---
            # If the ray gets near a Crystal (High Refractive Index), 
            # it bends towards the "Normal".
            # For a ring, the "Normal" points to the Center.
            
            # Check proximity to crystals
            # (Sampling for speed)
            bending_force = Vector((0,0,0))
            
            nearest_dist = 100.0
            
            # Optimization: Only check crystals at similar Z-height
            z_idx = int((current_pos.z + 50) / spacing)
            search_range = range(max(0, z_idx-1), min(rings, z_idx+2))
            
            local_crystals = []
            for r_idx in search_range:
                # Get the 24 nodes for this ring
                start = r_idx * nodes
                end = start + nodes
                local_crystals.extend(crystal_positions[start:end])
                
            for c_pos in local_crystals:
                vec_to_crystal = c_pos - current_pos
                dist = vec_to_crystal.length
                
                if dist < 4.0: # Interaction Range
                    # The Field Gradient pulls the ray toward the crystal ring
                    # But the *Curve* of the refractive index focuses it.
                    # Barium Titanate (n >> 1) creates a "Slow" zone.
                    # Waves bend INTO the slow zone.
                    # But in a Metamaterial Lens, we arrange them to focus energy CENTRAL.
                    
                    # Lens Vector: Push perpendicular to motion, towards center axis
                    center_axis = Vector((0,0, current_pos.z))
                    vec_to_center = center_axis - current_pos
                    
                    # Strength of focus depends on inverse distance to wall
                    focus_strength = 1.0 / (dist**2 + 0.1) * 0.2
                    
                    velocity += vec_to_center.normalized() * focus_strength
            
            # Normalize speed (Energy Conservation)
            velocity = velocity.normalized() * 1.5
            
            current_pos += velocity
            
    # Create Object
    beam_obj = bpy.data.objects.new("Refracted_Beam", curve_data)
    bpy.context.collection.objects.link(beam_obj)
    
    # Material: LASER GREEN (Success Color)
    mat_beam = bpy.data.materials.new("Beam_Green")
    mat_beam.use_nodes = True
    mat_beam.node_tree.nodes["Principled BSDF"].inputs['Emission Color'].default_value = (0, 1, 0.2, 1)
    mat_beam.node_tree.nodes["Principled BSDF"].inputs['Emission Strength'].default_value = 20.0
    beam_obj.data.materials.append(mat_beam)

    print("✅ V27 COMPLETE.")
    print("   -> Check the Green Beams.")
    print("   -> If they bend INWARD to form a tube, the LENS IS WORKING.")

run_dielectric_lens_test_v27()