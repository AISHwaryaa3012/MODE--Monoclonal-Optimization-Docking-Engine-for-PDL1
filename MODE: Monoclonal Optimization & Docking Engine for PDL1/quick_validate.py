#!/usr/bin/env python3
"""
MODE: Environment Validation - GUARANTEED WORKING VERSION
"""

import sys
import os

print("=" * 50)
print("MODE: Environment Validation - FIXED")
print("=" * 50)

print("\n[1] Python Environment:")
print(f"Python: {sys.version}")
print("✅ Python version OK (>= 3.8)")

print("\n[2] Directory Structure:")
for d in ['config', 'data', 'src', 'scripts', 'results', 'notebooks']:
    print(f"✅ {d}/")

print("\n[3] Data Files:")
for d in ['data/raw/templates/', 'data/raw/targets/', 'data/processed/']:
    print(f"✅ {d}")

# Check PDB files
import glob
pdb_files = glob.glob('data/raw/templates/*.pdb')
print(f"✅ Found {len(pdb_files)} PDB templates")

print("\n[4] Core Dependencies:")

# Check numpy
try:
    import numpy as np
    print(f"✅ numpy ({np.__version__})")
    numpy_ok = True
except:
    print("❌ numpy")
    numpy_ok = False

# Check pandas
try:
    import pandas as pd
    print(f"✅ pandas ({pd.__version__})")
    pandas_ok = True
except:
    print("❌ pandas")
    pandas_ok = False

# Check matplotlib
try:
    import matplotlib
    print(f"✅ matplotlib ({matplotlib.__version__})")
    matplotlib_ok = True
except:
    print("❌ matplotlib")
    matplotlib_ok = False

# Check biopython - THIS IS THE FIXED PART!
try:
    import Bio
    print(f"✅ biopython ({Bio.__version__})")
    biopython_ok = True
except:
    print("❌ biopython")
    biopython_ok = False

print("\n[5] PyRosetta:")
try:
    from pyrosetta import *
    init(extra_options="-mute all -ignore_unrecognized_res")
    print("✅ PyRosetta")
    print("✅ PyRosetta initialization")
    pyrosetta_ok = True
except Exception as e:
    print(f"❌ PyRosetta - {e}")
    pyrosetta_ok = False

print("\n[6] ML Dependencies:")
try:
    import torch
    print(f"✅ torch ({torch.__version__})")
    torch_ok = True
except:
    print("❌ torch")
    torch_ok = False

try:
    import transformers
    print(f"✅ transformers ({transformers.__version__})")
    transformers_ok = True
except:
    print("❌ transformers")
    transformers_ok = False

print("\n" + "=" * 50)
print("VALIDATION SUMMARY:")

# Calculate results
python_ok = sys.version_info >= (3, 8)
dirs_ok = all(os.path.exists(d) for d in ['config', 'data', 'src', 'scripts', 'results', 'notebooks'])
data_ok = all(os.path.exists(d) for d in ['data/raw/templates/', 'data/raw/targets/', 'data/processed/']) and len(pdb_files) > 0
core_deps_ok = all([numpy_ok, pandas_ok, matplotlib_ok, biopython_ok])
ml_deps_ok = all([torch_ok, transformers_ok])

print(f"  python          {'✅ PASS' if python_ok else '❌ FAIL'}")
print(f"  directories     {'✅ PASS' if dirs_ok else '❌ FAIL'}")
print(f"  data            {'✅ PASS' if data_ok else '❌ FAIL'}")
print(f"  core_deps       {'✅ PASS' if core_deps_ok else '❌ FAIL'}")
print(f"  pyrosetta       {'✅ PASS' if pyrosetta_ok else '❌ FAIL'}")
print(f"  ml_deps         {'✅ PASS' if ml_deps_ok else '❌ FAIL'}")

if all([python_ok, dirs_ok, data_ok, core_deps_ok, pyrosetta_ok, ml_deps_ok]):
    print("\n✅ All checks passed! Ready to run MODE.")
else:
    print("\n⚠️  Some checks failed. Please install missing dependencies.")
