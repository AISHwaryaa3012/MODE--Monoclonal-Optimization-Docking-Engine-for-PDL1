#!/usr/bin/env python3
"""
Antibody validation script
"""

import sys
import argparse
from pathlib import Path
import json

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from config import config, paths
from src.core.validation_engine import AntibodyValidator

def validate_single_antibody(pdb_path: str):
    """Validate a single antibody"""
    print(f"\n🔍 Validating: {Path(pdb_path).name}")
    print("-" * 40)
    
    validator = AntibodyValidator(config)
    results = validator.validate_antibody(pdb_path)
    
    if results:
        print(f"\n✅ Validation complete!")
        print(f"Composite score: {results.get('composite_score', 0):.3f}/1.0")
        return results
    else:
        print("\n❌ Validation failed")
        return None

def validate_all_designs():
    """Validate all designs in results/designs"""
    print("\n🔍 Validating all designs")
    print("=" * 40)
    
    designs_dir = paths.DESIGNS_DIR
    
    if not designs_dir.exists():
        print(f"❌ Designs directory not found: {designs_dir}")
        return []
    
    pdb_files = list(designs_dir.glob("*.pdb"))
    
    if not pdb_files:
        print("⚠️  No PDB files found")
        return []
    
    print(f"Found {len(pdb_files)} antibody designs:")
    for pdb_file in pdb_files:
        print(f"  📄 {pdb_file.name}")
    
    validator = AntibodyValidator(config)
    all_results = []
    
    for pdb_file in pdb_files:
        results = validator.validate_antibody(str(pdb_file))
        if results:
            all_results.append(results)
    
    # Create summary
    if all_results:
        validator.create_validation_summary(all_results)
        print(f"\n✅ Validated {len(all_results)} antibodies")
    else:
        print("\n⚠️  No validations completed")
    
    return all_results

def show_validation_report(antibody_name: str = None):
    """Show validation report"""
    validator = AntibodyValidator(config)
    
    if antibody_name:
        # Specific antibody
        report = validator.get_validation_report(antibody_name)
        if report:
            print(f"\n📋 Validation Report: {antibody_name}")
            print("=" * 40)
            print(json.dumps(report, indent=2))
        else:
            print(f"❌ No validation report found for {antibody_name}")
    else:
        # All antibodies
        reports = validator.get_validation_report()
        if reports:
            print(f"\n📋 Validation Reports ({len(reports)} total)")
            print("=" * 40)
            
            for report in reports:
                antibody = report.get('antibody', 'unknown')
                score = report.get('composite_score', 0)
                print(f"  {antibody}: {score:.3f}/1.0")
        else:
            print("❌ No validation reports found")

def main():
    """Main function"""
    parser = argparse.ArgumentParser(description="Validate antibody designs")
    
    parser.add_argument("pdb_file", nargs="?", help="PDB file to validate")
    parser.add_argument("--all", action="store_true", help="Validate all designs")
    parser.add_argument("--report", metavar="ANTIBODY", help="Show validation report")
    parser.add_argument("--list", action="store_true", help="List available designs")
    
    args = parser.parse_args()
    
    print(f"\n🔬 MODE: Antibody Validation")
    print(f"Project: {config.PROJECT_NAME}")
    
    if args.list:
        # List available designs
        designs = paths.list_designs()
        if designs:
            print(f"\n📁 Available designs ({len(designs)}):")
            for design in designs:
                print(f"  📄 {design.name}")
        else:
            print("\n⚠️  No designs found")
        return 0
    
    if args.report:
        # Show report
        show_validation_report(args.report)
        return 0
    
    if args.all:
        # Validate all
        validate_all_designs()
        return 0
    
    if args.pdb_file:
        # Validate single file
        if not Path(args.pdb_file).exists():
            # Check if it's in designs directory
            design_path = paths.DESIGNS_DIR / args.pdb_file
            if design_path.exists():
                validate_single_antibody(str(design_path))
            else:
                print(f"❌ PDB file not found: {args.pdb_file}")
        else:
            validate_single_antibody(args.pdb_file)
        return 0
    
    # No arguments - show help
    print("\nPlease specify an antibody to validate or use --all")
    print("\nExamples:")
    print("  python validate_antibody.py NOVEL_PDL1_ANTIBODY.pdb")
    print("  python validate_antibody.py --all")
    print("  python validate_antibody.py --report NOVEL_PDL1_ANTIBODY")
    print("  python validate_antibody.py --list")
    
    return 1

if __name__ == "__main__":
    sys.exit(main())