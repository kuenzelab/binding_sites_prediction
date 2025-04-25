'''This script calculates the propensity for ligand binding (PLB index) for every cluster obtained in post-GRaSP DBSCAN clustering and reranks them accordingly.'''

from Bio.PDB import PDBParser
import sys

# from Soga et al. (JCIM, 2007)
ra_values = {"ALA": 0.701, "CYS": 1.65, "ASP": 1.015, "GLU": 0.956, "PHE": 1.952,
             "GLY": 0.788, "HIS": 2.286, "ILE": 1.006, "LYS": 0.468, "LEU": 1.045,
             "MET": 1.894, "ASN": 0.811, "PRO": 0.212, "GLN": 0.669, "ARG": 0.916, 
             "SER": 0.883, "THR": 0.73, "VAL": 0.884, "TRP": 3.084, "TYR": 1.672}

def extract_residues_from_pdb(pdb_path):
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure("structure", pdb_path)
    residue_names = []
    
    for model in structure:
        for chain in model:
            for residue in chain:
                hetfield, resnum, icode = residue.id
                if hetfield == ' ':  
                    resname = residue.get_resname().upper()
                    residue_names.append(resname)
    return residue_names

def compute_plb_from_residues(residue_list):
    residue_counts = {}
    for resname in residue_list:
        if resname in residue_counts:
            residue_counts[resname] += 1
        else:
            residue_counts[resname] = 1

    plb = 0.0
    for resname in residue_counts:
        plb += residue_counts[resname] * ra_values[resname]
    
    return plb


pdb_file = sys.argv[1] 
residues = extract_residues_from_pdb(pdb_file)
plb_score = compute_plb_from_residues(residues)
print(f"{plb_score:.3f}")