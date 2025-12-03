#!/bin/bash

echo "========================================="
echo "   EPITOPE-FOCUSED ANTIBODY DESIGN"
echo "========================================="
echo "Target: PD-L1 residues 56, 58, 113, 115, 122, 123, 124"
echo "Template: 5X8M (durvalumab IgG)"
echo "========================================="

# Check for PyRosetta
echo -n "Checking PyRosetta... "
python3 -c "import pyrosetta; print('✓ Found PyRosetta')" || {
    echo "❌ PyRosetta not found!"
    exit 1
}

# Create output directory
mkdir -p results/epitope_designs

# Run the designer
echo -e "\n🚀 Running epitope designer..."
python3 src/core/epitope_designer.py

# List results
echo -e "\n📊 Generated files:"
ls -la results/epitope_designs/

echo -e "\n✅ Done!"
