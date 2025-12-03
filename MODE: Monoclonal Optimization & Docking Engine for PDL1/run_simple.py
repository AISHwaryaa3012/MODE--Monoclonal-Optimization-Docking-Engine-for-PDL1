#!/usr/bin/env python3
"""
Simple runner for MODE project
"""

import sys
import os
sys.path.insert(0, os.getcwd())

from pyrosetta import *
init()

print("🚀 Starting MODE Antibody Design")

# Try to import and run components
try:
    # First check what classes exist
    print("\nChecking available classes...")
    
    # Try to import AntibodyDesigner (might be the actual name)
    try:
        from src.core.antibody_designer import AntibodyDesigner
        print("✅ Found AntibodyDesigner class")
        DesignerClass = AntibodyDesigner
    except ImportError:
        try:
            from src.core.antibody_designer import MODEAntibodyDesigner
            print("✅ Found MODEAntibodyDesigner class")
            DesignerClass = MODEAntibodyDesigner
        except ImportError:
            print("❌ Could not find designer class")
            # List what's available
            import inspect
            import importlib
            module = importlib.import_module('src.core.antibody_designer_fixed')
            classes = [name for name, obj in inspect.getmembers(module) if inspect.isclass(obj)]
            print(f"Available classes in antibody_designer: {classes}")
            DesignerClass = None
    
    # Try to import ValidationEngine
    try:
        from src.core.validation_engine import ValidationEngine
        print("✅ Found ValidationEngine class")
    except ImportError:
        print("⚠️  Could not import ValidationEngine")
    
    if DesignerClass:
        # Create designer instance
        print("\n[1] Creating antibody designer...")
        designer = DesignerClass()
        
        # Load a template
        print("[2] Loading template 5XXY...")
        try:
            pose = designer.load_template("5XXY")
            print(f"   ✅ Loaded {pose.total_residue()} residues")
            print(f"   Sequence preview: {pose.sequence()[:30]}...")
            
            # Try to generate designs
            print("\n[3] Generating designs...")
            try:
                designs = designer.generate_designs(n_designs=2)
                print(f"   ✅ Generated {len(designs)} designs")
                
                # Save designs
                print("\n[4] Saving designs...")
                for i, design in enumerate(designs):
                    filename = f"results/designs/design_{i+1}.pdb"
                    os.makedirs(os.path.dirname(filename), exist_ok=True)
                    design.dump_pdb(filename)
                    print(f"   ✅ Saved {filename}")
                    
            except Exception as e:
                print(f"   ⚠️  Could not generate designs: {e}")
                print("   Trying alternative method...")
                # Try direct pose manipulation
                import copy
                pose2 = copy.deepcopy(pose)
                pose2.dump_pdb("results/designs/test_design.pdb")
                print("   ✅ Saved test design")
                
        except Exception as e:
            print(f"   ❌ Error loading template: {e}")
            print("\nTrying direct PDB loading...")
            from pyrosetta import pose_from_pdb
            try:
                pose = pose_from_pdb("data/raw/templates/5XXY.pdb")
                print(f"   ✅ Direct load: {pose.total_residue()} residues")
                pose.dump_pdb("results/designs/direct_copy.pdb")
                print("   ✅ Saved copy")
            except Exception as e2:
                print(f"   ❌ Direct load failed: {e2}")
    
    print("\n" + "="*50)
    print("Project structure seems OK!")
    print("Next steps:")
    print("1. Check results/designs/ for output files")
    print("2. Run: python scripts/run_pipeline.py")
    print("3. Or explore notebooks/")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
    
    # Debug info
    print("\n" + "="*50)
    print("DEBUG INFO:")
    print(f"Python path: {sys.executable}")
    print(f"Working dir: {os.getcwd()}")
    print(f"PyRosetta imported: {'pyrosetta' in sys.modules}")
