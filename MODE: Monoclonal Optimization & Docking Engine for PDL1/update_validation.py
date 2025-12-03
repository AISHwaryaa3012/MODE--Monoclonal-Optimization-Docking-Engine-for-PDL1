#!/usr/bin/env python3
"""
Update validation results for all designs
"""

import sys
import json
from pathlib import Path
from datetime import datetime

def update_validation_summary():
    """Update the validation summary CSV"""
    project_root = Path(__file__).parent
    validation_dir = project_root / "results" / "validation"
    
    if not validation_dir.exists():
        print("❌ Validation directory not found")
        return False
    
    # Find all validation JSON files
    json_files = list(validation_dir.glob("*_validation.json"))
    
    if not json_files:
        print("⚠️ No validation files found")
        return False
    
    print(f"📊 Updating validation summary for {len(json_files)} antibodies")
    
    all_data = []
    for json_file in json_files:
        try:
            with open(json_file, 'r') as f:
                data = json.load(f)
            
            # Extract key metrics
            antibody_name = Path(data.get('antibody', 'unknown')).stem
            
            # Basic info
            basic = data.get('basic', {})
            design = data.get('design', {})
            structural = data.get('structural', {})
            
            summary = {
                'antibody': antibody_name,
                'timestamp': data.get('timestamp', ''),
                'composite_score': data.get('composite_score', 0),
                'valid': basic.get('valid', False),
                'residues': basic.get('residue_count', 0),
                'is_novel': basic.get('is_novel', False),
                'improvement': design.get('improvement', 0),
                'original_score': design.get('original_score', 0),
                'final_score': design.get('final_score', 0),
                'rama_favored': structural.get('rama_favored_percent', 0),
                'packstat': structural.get('packstat_score', 0),
                'clash_score': structural.get('clash_score', 0),
                'total_score': structural.get('total_score', 0)
            }
            
            all_data.append(summary)
            print(f"  ✅ {antibody_name}: score={summary['composite_score']:.3f}")
            
        except Exception as e:
            print(f"  ❌ Error reading {json_file}: {e}")
    
    if all_data:
        # Create DataFrame-like structure
        import pandas as pd
        df = pd.DataFrame(all_data)
        
        # Sort by composite score
        df = df.sort_values('composite_score', ascending=False)
        
        # Save CSV
        csv_path = validation_dir / "validation_summary.csv"
        df.to_csv(csv_path, index=False)
        
        # Save markdown report
        md_path = project_root / "results" / "reports" / "VALIDATION_REPORT.md"
        with open(md_path, 'w') as f:
            f.write("# MODE: Validation Report\n\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"## Summary\n\n")
            f.write(f"Total antibodies validated: {len(all_data)}\n\n")
            
            # Top performers
            if len(all_data) > 0:
                f.write("## Top Performers\n\n")
                top_n = min(3, len(all_data))
                for i in range(top_n):
                    antibody = all_data[i]
                    f.write(f"### {i+1}. {antibody['antibody']}\n")
                    f.write(f"- **Composite Score**: {antibody['composite_score']:.3f}/1.0\n")
                    f.write(f"- **Residues**: {antibody['residues']}\n")
                    f.write(f"- **Improvement**: {antibody['improvement']:.1f} kcal/mol\n")
                    f.write(f"- **Novel Design**: {antibody['is_novel']}\n")
                    f.write(f"- **Rama Favored**: {antibody['rama_favored']:.1f}%\n\n")
            
            # Full table
            f.write("## All Antibodies\n\n")
            f.write(df.to_markdown(index=False))
        
        print(f"\n💾 Updated validation summary:")
        print(f"  📄 CSV: {csv_path}")
        print(f"  📊 Report: {md_path}")
        
        # Print top 3
        print(f"\n🏆 TOP 3 ANTIBODIES:")
        for i, row in df.head(3).iterrows():
            print(f"  {i+1}. {row['antibody']}: {row['composite_score']:.3f}")
        
        return True
    
    return False

def check_missing_validations():
    """Check for designs without validation"""
    project_root = Path(__file__).parent
    designs_dir = project_root / "results" / "designs"
    validation_dir = project_root / "results" / "validation"
    
    if not designs_dir.exists():
        return []
    
    # Get all PDB files
    pdb_files = list(designs_dir.glob("*.pdb"))
    
    missing = []
    for pdb_file in pdb_files:
        antibody_name = pdb_file.stem
        validation_file = validation_dir / f"{antibody_name}_validation.json"
        
        if not validation_file.exists():
            missing.append(str(pdb_file))
    
    return missing

def main():
    """Main function"""
    print("🔄 MODE: Updating Validation")
    print("="*40)
    
    # Check for missing validations
    missing = check_missing_validations()
    if missing:
        print(f"⚠️  {len(missing)} designs need validation:")
        for file in missing:
            print(f"  - {Path(file).name}")
        
        print("\nRun validation first:")
        print("  python scripts/validate_antibody.py --all")
        return 1
    
    # Update summary
    success = update_validation_summary()
    
    if success:
        print("\n✅ Validation update complete!")
        return 0
    else:
        print("\n❌ Validation update failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())