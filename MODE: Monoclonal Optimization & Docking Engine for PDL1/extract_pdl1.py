from Bio import PDB
import os

def extract_pdl1_from_complex(input_pdb, output_pdb, chain_id='A'):
    """Extract PD-L1 chain from complex"""
    parser = PDB.PDBParser()
    io = PDB.PDBIO()
    
    structure = parser.get_structure('complex', input_pdb)
    
    # Create new structure with only PD-L1 chain
    class ChainSelect(PDB.Select):
        def accept_chain(self, chain):
            return chain.id == chain_id
    
    io.set_structure(structure)
    io.save(output_pdb, ChainSelect())
    print(f"✅ Extracted chain {chain_id} from {input_pdb} to {output_pdb}")

# Extract PD-L1 from atezolizumab complex
extract_pdl1_from_complex(
    "/Users/aishwaryaadepu/Downloads/5X8L_PD-L1_complex_with_atezolizumab.pdb",
    "data/raw/targets/PDL1.pdb",
    chain_id='A'  # Typically chain A is PD-L1
)
