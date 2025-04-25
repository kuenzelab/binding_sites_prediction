'''This script calculates center-to-center distance (DCC) between the predicted binding site and the actual ligand position.'''

import numpy as np
from openbabel import pybel
import sys
import os


ligand_pdb_file = sys.argv[1]
pocket_pdb_file = sys.argv[2]
filename = os.path.basename(pocket_pdb_file).split('_')
pocket_name = filename[1] + filename[2].split('.')[0]

pocket_molecule = next(pybel.readfile(pocket_pdb_file.split('.')[-1], pocket_pdb_file))
pocket_coords = np.array([atom.coords for atom in pocket_molecule.atoms])

def calculate_center(coords):
    return np.mean(coords, axis=0)

def calculate_distance(point1, point2):
    # Euclidean distance between two 3D points
    return np.linalg.norm(point1 - point2)

pocket_center = calculate_center(pocket_coords)

ligand_file = open(ligand_pdb_file, 'r')
ligand_lines = ligand_file.read().split('\n')
ligand_file.close()

current_ligand = []
dcc_list = []


for line in ligand_lines:
    if line.startswith('HETATM') or line.startswith('ATOM'):
        current_ligand.append(line)

    elif line.startswith('TER') and current_ligand:
        ligand_mol = pybel.readstring('pdb', '\n'.join(current_ligand))
        ligand_coords = np.array([atom.coords for atom in ligand_mol.atoms])
        ligand_center = calculate_center(ligand_coords)
        distance = calculate_distance(pocket_center, ligand_center)
        dcc_list.append(distance)
        current_ligand = []
    

if current_ligand:
    ligand_mol = pybel.readstring('pdb', '\n'.join(current_ligand))
    ligand_coords = np.array([atom.coords for atom in ligand_mol.atoms])
    ligand_center = calculate_center(ligand_coords)
    distance = calculate_distance(pocket_center, ligand_center)
    dcc_list.append(distance)
dcc = min(dcc_list)

print(pocket_name + f" {dcc:.2f}")