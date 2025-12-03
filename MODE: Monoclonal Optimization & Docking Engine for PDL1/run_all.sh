#!/bin/bash

# MODE: Complete Pipeline Execution Script
# Run all components in sequence

set -e  # Exit on error

echo "========================================"
echo "MODE: Complete Pipeline Execution"
echo "========================================"

# 1. Environment check
echo "[1/6] Checking environment..."
python quick_validate.py

# 2. Run antibody design
echo "[2/6] Running antibody design..."
python scripts/run_pipeline.py --design-only

# 3. Validate designs
echo "[3/6] Validating designs..."
python scripts/validate_antibody.py --all

# 4. Generate reports
echo "[4/6] Generating reports..."
python scripts/generate_report.py

# 5. Verify system
echo "[5/6] System verification..."
python verify_all.py

# 6. Update validation
echo "[6/6] Updating validation..."
python update_validation.py

echo "========================================"
echo "✅ Pipeline completed successfully!"
echo "Results available in: results/"
echo "========================================"

# Open the summary report
if [[ -f "results/reports/DESIGN_SUMMARY.md" ]]; then
    echo ""
    echo "📊 DESIGN SUMMARY:"
    cat "results/reports/DESIGN_SUMMARY.md" | head -20
fi#!/usr/bin/env python3
"""
Quick validation script for MODE environment
"""

import sys
import os
import json
from pathlib import Path
import importlib.util

def check_python_version():
    """Check Python version"""
    version = sys.version_info
    print(f"Python: {sys.version}")
    if version.major == 3 and version.minor >= 8:
        print("✅ Python version OK (>= 3.8)")
        return True
    else:
        print("❌ Python 3.8+ required")
        return False

def check_import(module_name):
    """Check if module can be imported"""
    try:
        spec = importlib.util.find_spec(module_name)
        if spec is not None:
            print(f"✅ {module_name}")
            return True
        else:
            print(f"❌ {module_name}")
            return False
    except:
        print(f"❌ {module_name}")
        return False

def check_directory_structure():
    """Check project directory structure"""
    required_dirs = [
        "config",
        "data",
        "src",
        "scripts",
        "results",
        "notebooks"
    ]
    
    all_ok = True
    for dir_name in required_dirs:
        if Path(dir_name).exists():
            print(f"✅ {dir_name}/")
        else:
            print(f"❌ {dir_name}/ (missing)")
            all_ok = False
    
    return all_ok

def check_data_files():
    """Check for required data files"""
    data_dir = Path("data")
    required_subdirs = ["raw/templates", "raw/targets", "processed"]
    
    all_ok = True
    for subdir in required_subdirs:
        path = data_dir / subdir
        if path.exists():
            print(f"✅ data/{subdir}/")
        else:
            print(f"⚠️  data/{subdir}/ (creating)")
            path.mkdir(parents=True, exist_ok=True)
            all_ok = False
    
    # Check for template PDBs
    template_dir = data_dir / "raw" / "templates"
    pdb_files = list(template_dir.glob("*.pdb"))
    if pdb_files:
        print(f"✅ Found {len(pdb_files)} PDB templates")
    else:
        print("⚠️  No PDB templates found in data/raw/templates/")
        print("   Please download:")
        print("   - 5XXY.pdb (Atezolizumab Fab)")
        print("   - 5XJ4.pdb (Durvalumab scFv)")
    
    return all_ok

def check_pyrosetta():
    """Check PyRosetta installation"""
    try:
        import pyrosetta
        from pyrosetta import init, pose_from_pdb
        print("✅ PyRosetta")
        
        # Try to initialize
        try:
            init("-mute all")
            print("✅ PyRosetta initialization")
            return True
        except:
            print("⚠️  PyRosetta initialization failed")
            return False
    except ImportError:
        print("❌ PyRosetta not installed")
        print("   Install from: https://www.pyrosetta.org/downloads")
        return False

def main():
    """Run all checks"""
    print("\n" + "="*50)
    print("MODE: Environment Validation")
    print("="*50)
    
    results = {}
    
    # 1. Python version
    print("\n[1] Python Environment:")
    results['python'] = check_python_version()
    
    # 2. Directory structure
    print("\n[2] Directory Structure:")
    results['directories'] = check_directory_structure()
    
    # 3. Data files
    print("\n[3] Data Files:")
    results['data'] = check_data_files()
    
    # 4. Core dependencies
    print("\n[4] Core Dependencies:")
    core_modules = [
        "numpy", "pandas", "matplotlib", "biopython",
        "scipy", "sklearn", "seaborn"
    ]
    results['core_deps'] = all(check_import(m) for m in core_modules)
    
    # 5. PyRosetta
    print("\n[5] PyRosetta:")
    results['pyrosetta'] = check_pyrosetta()
    
    # 6. ML dependencies
    print("\n[6] ML Dependencies:")
    ml_modules = ["torch", "transformers"]
    results['ml_deps'] = all(check_import(m) for m in ml_modules)
    
    # Summary
    print("\n" + "="*50)
    print("VALIDATION SUMMARY:")
    
    all_passed = all(results.values())
    for key, value in results.items():
        status = "✅ PASS" if value else "❌ FAIL"
        print(f"  {key:15} {status}")
    
    # Save results
    results_file = Path("results/system_verification.json")
    results_file.parent.mkdir(parents=True, exist_ok=True)
    
    with open(results_file, 'w') as f:
        json.dump({
            'timestamp': str(Path(__file__).stat().st_mtime),
            'results': results,
            'all_passed': all_passed
        }, f, indent=2)
    
    if all_passed:
        print("\n🎉 All checks passed! MODE is ready to use.")
        print("Run: ./run_all.sh or python scripts/run_pipeline.py")
    else:
        print("\n⚠️  Some checks failed. Please install missing dependencies.")
        print("See requirements.txt and requirements_docking.txt")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())