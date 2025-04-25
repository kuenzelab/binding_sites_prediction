'''This script calculates distance between the membrane center and the ligand binding site.'''

from Bio import PDB
import numpy as np
import sys

def parse_pdb(pdb_file):
    parser = PDB.PDBParser(QUIET=True)
    structure = parser.get_structure("complex", pdb_file)
    return structure

def calculate_membr_center(pdb_file):
    parser = PDB.PDBParser(QUIET=True)
    structure = parser.get_structure("complex", pdb_file)

    dum_atoms = []

    for model in structure:
        for chain in model:
            for residue in chain:
                if "DUM" in residue.resname:
                    for atom in residue:
                        dum_atoms.append(atom.get_coord())

    if dum_atoms:
        coordinates = np.array(dum_atoms)
        center = np.mean(coordinates, axis=0)
        return center

#absolute difference in the z-coordinate between two points
def calculate_distance_z(coord1, coord2):
    return coord1[2] - coord2[2]



pdb_file = sys.argv[1]
ligand_name = "AMR"
structure = parse_pdb(pdb_file)
center_membrane = calculate_membr_center(pdb_file)



ligand_atoms = []
for model in structure:
    for chain in model:
        for residue in chain:
            if residue.resname == ligand_name:
                for atom in residue:
                    ligand_atoms.append(atom.get_coord())

if ligand_atoms:
    coordinates_ligand = np.array(ligand_atoms)
    center_ligand = np.mean(coordinates_ligand, axis=0)
 

    
    z_distance = calculate_distance_z(center_ligand, center_membrane)
    print("Distance between membrane and ligand z-coord:",f" {z_distance:.2f}")