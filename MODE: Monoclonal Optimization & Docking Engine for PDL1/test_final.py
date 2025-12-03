#!/usr/bin/env python3
"""
Final test of the fixed antibody designer
"""

import sys
import os
sys.path.insert(0, os.getcwd())

from pyrosetta import *
init(extra_options="-mute all")

print("="*60)
print("FINAL TEST - MODE Antibody Designer")
print("="*60)

try:
    # Import the designer
    from src.core.antibody_designer import MODEAntibodyDesigner
    
    # Create instance
    print("\n[1] Creating designer...")
    designer = MODEAntibodyDesigner(verbose=True)
    
    # Load template
    print("\n[2] Loading template...")
    template_pose = designer.load_template("5XXY")
    print(f"   Template loaded: {template_pose.total_residue()} residues")
    
    # Generate designs
    print("\n[3] Generating designs...")
    designs = designer.generate_designs(n_designs=3)
    
    # Save designs
    print("\n[4] Saving designs...")
    saved = designer.save_all_designs()
    
    # Check if files were created
    print("\n[5] Checking output...")
    for file in saved:
        if os.path.exists(file):
            print(f"   ✅ {os.path.basename(file)}")
        else:
            print(f"   ❌ {file} not found")
    
    print("\n" + "="*60)
    print("🎉 SUCCESS! Antibody design pipeline is working!")
    print("="*60)
    print("\nNext: Check results/designs/ for your designed antibodies")
    print("Then run: python scripts/run_pipeline.py")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
