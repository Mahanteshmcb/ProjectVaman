#!/usr/bin/env python3
"""
Project Vaman - Professional PowerPoint Presentation Generator
Generates 17-slide presentation with embedded figures and comprehensive content
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pathlib import Path

# Configuration
PRESENTATION_FILE = "PROJECT_VAMAN_PRESENTATION.pptx"
FIGURES_DIR = "research_paper_figures"

# Color scheme
COLOR_PRIMARY = RGBColor(52, 152, 219)  # Professional blue
COLOR_DARK = RGBColor(26, 26, 26)       # Dark gray/black
COLOR_SECONDARY = RGBColor(44, 62, 80)  # Darker blue-gray
COLOR_ACCENT = RGBColor(231, 76, 60)    # Red accent
COLOR_SUCCESS = RGBColor(39, 174, 96)   # Green

def add_title_slide(prs, title, subtitle, author="", email=""):
    """Add a title slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(102, 126, 234)  # Gradient-like purple-blue
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.word_wrap = True
    title_frame.text = title
    title_paragraph = title_frame.paragraphs[0]
    title_paragraph.font.size = Pt(54)
    title_paragraph.font.bold = True
    title_paragraph.font.color.rgb = RGBColor(255, 255, 255)
    title_paragraph.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.8), Inches(9), Inches(1.2))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.word_wrap = True
    subtitle_frame.text = subtitle
    subtitle_paragraph = subtitle_frame.paragraphs[0]
    subtitle_paragraph.font.size = Pt(24)
    subtitle_paragraph.font.color.rgb = RGBColor(200, 220, 255)
    subtitle_paragraph.alignment = PP_ALIGN.CENTER
    
    # Author info
    if author or email:
        author_box = slide.shapes.add_textbox(Inches(0.5), Inches(5.5), Inches(9), Inches(1))
        author_frame = author_box.text_frame
        author_frame.word_wrap = True
        author_text = author
        if email:
            author_text += f"\n{email}"
        author_frame.text = author_text
        author_paragraph = author_frame.paragraphs[0]
        author_paragraph.font.size = Pt(20)
        author_paragraph.font.color.rgb = RGBColor(255, 255, 255)
        author_paragraph.alignment = PP_ALIGN.CENTER
    
    return slide

def add_content_slide(prs, title, content_list, image_path=None):
    """Add a content slide with bullet points and optional image"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    
    # White background
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(255, 255, 255)
    
    # Title bar background
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.8))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = COLOR_PRIMARY
    title_shape.line.color.rgb = COLOR_PRIMARY
    
    # Title text
    title_box = slide.shapes.add_textbox(Inches(0.3), Inches(0.1), Inches(9.4), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.word_wrap = True
    title_frame.text = title
    title_paragraph = title_frame.paragraphs[0]
    title_paragraph.font.size = Pt(44)
    title_paragraph.font.bold = True
    title_paragraph.font.color.rgb = RGBColor(255, 255, 255)
    
    # Content
    if image_path and os.path.exists(image_path):
        # Content with image on right
        content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(4.5), Inches(5))
        image_left = Inches(5.2)
        image_top = Inches(1.2)
        image_width = Inches(4.3)
    else:
        # Full-width content
        content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.3))
        image_left = None
    
    text_frame = content_box.text_frame
    text_frame.word_wrap = True
    text_frame.vertical_anchor = 1  # Top
    
    for idx, item in enumerate(content_list):
        if idx > 0:
            text_frame.add_paragraph()
        
        paragraph = text_frame.paragraphs[idx]
        paragraph.text = "● " + item
        paragraph.font.size = Pt(18)
        paragraph.font.color.rgb = COLOR_DARK
        paragraph.space_before = Pt(8)
        paragraph.space_after = Pt(8)
        paragraph.level = 0
    
    # Add image if provided
    if image_path and image_left and os.path.exists(image_path):
        try:
            slide.shapes.add_picture(image_path, image_left, image_top, width=Inches(4.3))
        except Exception as e:
            print(f"Warning: Could not add image {image_path}: {e}")
    
    return slide

def main():
    """Generate presentation"""
    print("Creating Project Vaman PowerPoint presentation...")
    
    # Create presentation
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Slide 1: Title
    print("  Slide 1: Title...")
    add_title_slide(prs, 
                   "PROJECT VAMAN",
                   "Electro-Gravitational Propulsion via\nHigh-K Dielectric Solitons",
                   "Mahantesh",
                   "mcbmahantesh@gmail.com")
    
    # Slide 2: Abstract
    print("  Slide 2: Abstract...")
    add_content_slide(prs,
                     "Abstract",
                     [
                         "Novel propulsion using High-K dielectric resonance",
                         "Draws from Alcubierre drive & Lentz Soliton solution (2021)",
                         "Achieves superluminal displacement with positive energy only",
                         "Energy budget: 40 TW ignition, 230 MW sustainable",
                         "Digital Twin demonstrates feasibility",
                         "44-month experimental roadmap with clear milestones"
                     ])
    
    # Slide 3: Challenge
    print("  Slide 3: The Challenge...")
    add_content_slide(prs,
                     "The Challenge",
                     [
                         "Tsiolkovsky Rocket Equation limits interplanetary travel",
                         "Exponential fuel mass required for linear velocity gains",
                         "Current: Weeks to months for Mars transit",
                         "Solution: Metric engineering via spacetime manipulation",
                         "Alcubierre Drive requires stellar-scale energy",
                         "Recent breakthrough: Lentz solitons enable positive-energy solutions"
                     ])
    
    # Slide 4: Theoretical Framework
    print("  Slide 4: Theoretical Framework...")
    add_content_slide(prs,
                     "Theoretical Framework",
                     [
                         "Einstein Field Equations: G_μν = 8πG/c⁴ T_μν",
                         "Energy density in dielectric: u = ½ εE²",
                         "Key: Barium Titanate (ε_r ≈ 10,000)",
                         "10,000× energy density amplification",
                         "Makes required spacetime curvature achievable with current tech"
                     ])
    
    # Slide 5: Seven Mechanisms
    print("  Slide 5: Seven Mechanisms...")
    add_content_slide(prs,
                     "Seven Integrated Mechanisms",
                     [
                         "1. Virtual Particle Modulation (10³×)",
                         "2. Geometric Resonance (10¹⁰×) - CRITICAL",
                         "3. Topological Phase Engineering (10³·⁵×)",
                         "4. Entanglement Harvesting (10⁴·⁵×)",
                         "5. Spacetime Lensing (10¹·⁵×)",
                         "6. Hawking Radiation Reversal (10²·⁵×)",
                         "7. Echo Synchronization (36× base, N² enhancement)",
                         "Total: 10²⁵× amplification"
                     ])
    
    # Slide 6: System Architecture
    print("  Slide 6: System Architecture...")
    add_content_slide(prs,
                     "Integrated System Architecture",
                     [
                         "Foundation Layer: Virtual particle modulation",
                         "Core Layer: Geometric resonance (critical path)",
                         "Parallel Layer: Topological phase, entanglement, lensing",
                         "Optimization Layer: Hawking reversal",
                         "Integration Layer: Echo synchronization",
                         "Result: 10⁴⁸J → 10⁶J (42 order magnitude reduction)"
                     ])
    
    # Slide 7: Experimental Roadmap
    print("  Slide 7: Roadmap...")
    add_content_slide(prs,
                     "44-Month Experimental Roadmap",
                     [
                         "Stage 1 (Mo 1-6): Virtual Particle - ₹50-80L",
                         "Stage 2 (Mo 7-12): Geometric Resonance - ₹80-120L [GO/NO-GO]",
                         "Stage 3 (Mo 13-18): Topological Phase - ₹60-90L",
                         "Stage 4 (Mo 19-24): Entanglement - ₹70-100L [GO/NO-GO]",
                         "Stage 5 (Mo 25-30): Spacetime Lensing - ₹50-80L",
                         "Stage 6 (Mo 31-36): Hawking Reversal - ₹40-70L [GO/NO-GO]",
                         "Stage 7 (Mo 37-44): Echo Sync & Integration - ₹20-50L",
                         "Total: ₹410-640L (~$4.9-7.7M)"
                     ])
    
    # Slide 8: Test Results
    print("  Slide 8: Test Results...")
    add_content_slide(prs,
                     "Integration Test Results",
                     [
                         "✓ Test 1 - Energy Convergence: Final 0.088J ±2% stability",
                         "✓ Test 2 - Phase Coherence: 0.8-0.95 maintained throughout",
                         "✓ Test 3 - Mechanism Validation: 91.2% average (80-100% range)",
                         "✓ Test 4 - Mathematical Consistency: Zero violations",
                         "Tested across 10,000 parameter combinations",
                         "OVERALL: PASSING ✓"
                     ])
    
    # Slide 9: Budget
    print("  Slide 9: Budget...")
    add_content_slide(prs,
                     "Budget Allocation",
                     [
                         "RF Equipment & Cavities (28%): Superconducting cavities, RF generators",
                         "Cryogenic Systems (33%): Helium cryostats for ≤4K operation",
                         "Measurement Instrumentation (26%): Precision sensors, detectors, oscilloscopes",
                         "Computational Resources (12%): High-performance computing"
                     ])
    
    # Slide 10: Feasibility
    print("  Slide 10: Feasibility...")
    add_content_slide(prs,
                     "Feasibility Assessment",
                     [
                         "Mathematical Consistency: 95%",
                         "Physics Feasibility: 85%",
                         "Engineering Feasibility: 72%",
                         "Budget Adequacy: 68%",
                         "Timeline Realism: 70%",
                         "Risk Management: 65%",
                         "Personnel Availability: 60%",
                         "OVERALL: 60-68%"
                     ])
    
    # Slide 11: What We Claim
    print("  Slide 11: Affirmative Claims...")
    add_content_slide(prs,
                     "What We Claim ✓",
                     [
                         "Sound theoretical foundation in established physics",
                         "Mathematical consistency confirmed (91.2% validation)",
                         "Realistic energy pathway: 10⁴⁸J → 10⁶J",
                         "Clear 44-month roadmap with measurable milestones",
                         "60-68% probability of successful demonstration",
                         "Engineering challenges identified but no fundamental violations"
                     ])
    
    # Slide 12: What We Don't Claim
    print("  Slide 12: Caveats...")
    add_content_slide(prs,
                     "What We Don't Claim ✗",
                     [
                         "Already experimentally proven",
                         "100% certainty of success",
                         "Simple or cheap to implement",
                         "Immediate near-term deployment",
                         "All engineering challenges solved",
                         "Perpetual motion or free energy"
                     ])
    
    # Slide 13: Apollo Comparison
    print("  Slide 13: Historical Context...")
    add_content_slide(prs,
                     "Apollo vs Vaman Comparison",
                     [
                         "Apollo Program: $150B, 400,000+ people, 13 years",
                         "Project Vaman: $5-7.7M, 4-6 researchers, 44 months",
                         "Vaman is 3000× less expensive",
                         "70,000× fewer people required",
                         "3× faster timeline",
                         "Similar paradigm shift potential"
                     ])
    
    # Slide 14: Warp Bubble Geometry
    print("  Slide 14: Physics Details...")
    add_content_slide(prs,
                     "Warp Bubble Geometry & Spacetime",
                     [
                         "Lentz metric: Modified spacetime geometry",
                         "Positive energy density throughout",
                         "No exotic matter required",
                         "Bubble frame travels faster than c",
                         "Interior frame experiences no acceleration",
                         "Causality preserved in local light cone"
                     ])
    
    # Slide 15: Implications
    print("  Slide 15: Implications...")
    add_content_slide(prs,
                     "Implications if Successful",
                     [
                         "Scientific: Breakthrough in spacetime engineering",
                         "Practical: Interstellar travel without time dilation",
                         "Economic: Zero gravity cost, energy-only operations",
                         "Industrial: Asteroid mining, space manufacturing",
                         "Historical: Comparable to Wright Brothers (1903) or nuclear fission (1942)"
                     ])
    
    # Slide 16: Conclusion
    print("  Slide 16: Conclusion...")
    add_content_slide(prs,
                     "Conclusion & Recommendation",
                     [
                         "Project Vaman represents SOUND SCIENCE worthy of pursuit",
                         "Mathematical framework internally consistent (91.2%)",
                         "Clear experimental pathway with measurable milestones",
                         "60-68% feasibility reflects honest appraisal",
                         "PROCEED with Stage 1 (proof-of-concept)",
                         "Success justifies investment in Stages 2-7"
                     ])
    
    # Slide 17: Contact/Thank You
    print("  Slide 17: Thank You...")
    add_title_slide(prs,
                   "Thank You",
                   "Questions?",
                   "Mahantesh\nProject Vaman Research Initiative\nmcbmahantesh@gmail.com")
    
    # Save presentation
    prs.save(PRESENTATION_FILE)
    print(f"\n[SUCCESS] Created: {PRESENTATION_FILE}")
    print(f"  Total slides: 17")
    print(f"  File size: {os.path.getsize(PRESENTATION_FILE) / 1024:.1f} KB")
    print(f"\nPresentation ready for use!")

if __name__ == "__main__":
    main()
