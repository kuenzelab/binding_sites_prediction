'''This script calculates discretized volume overlap (DVO) between the predicted binding site and the actual ligand position.'''


import numpy as np
from openbabel import pybel
import os
import sys
from scipy.spatial import ConvexHull


true_pocket = sys.argv[1]
pred_pocket = sys.argv[2]
filename = os.path.basename(pred_pocket).split('_')
pocket_name = filename[1] + filename[2].split('.')[0]

pred_mol = next(pybel.readfile(pred_pocket.split('.')[-1], pred_pocket))
pred_coords = np.array([atom.coords for atom in pred_mol.atoms])

with open(true_pocket, 'r') as true_file:
    true_lines = true_file.readlines()

current_chain = []
dvo_list = []

for line in true_lines:
    if line.startswith('ATOM') or line.startswith('HETATM'):
        current_chain.append(line)
    elif line.startswith('TER') and current_chain:
        current_chain_mol = pybel.readstring('pdb', ''.join(current_chain))
        current_chain_coords = np.array([atom.coords for atom in current_chain_mol.atoms])
        current_chain_hull = ConvexHull(current_chain_coords)

        points_within_true = 0
        for vertex in pred_coords:
            if all(current_chain_hull.equations[:, :-1] @ vertex + current_chain_hull.equations[:, -1] <= 0):
                points_within_true += 1
        if points_within_true:
            intersection = points_within_true
            union = len(set(map(tuple, np.vstack((pred_coords, current_chain_coords)))))
            dvo = intersection / union
            dvo_list.append(dvo)
        else:
            dvo = 0.00
            dvo_list.append(dvo)

if current_chain:
    current_chain_mol = pybel.readstring('pdb', ''.join(current_chain))
    current_chain_coords = np.array([atom.coords for atom in current_chain_mol.atoms])
    current_chain_hull = ConvexHull(current_chain_coords)
    points_within_true = 0
    for vertex in pred_coords:
        if all(current_chain_hull.equations[:, :-1] @ vertex + current_chain_hull.equations[:, -1] <= 0):
            points_within_true += 1
    if points_within_true:
        intersection = points_within_true
        union = len(set(map(tuple, np.vstack((pred_coords, current_chain_coords)))))
        dvo = intersection / union
        dvo_list.append(dvo)
    else:
        dvo = 0.00
        dvo_list.append(dvo)

dvo = max(dvo_list)
print(pocket_name + f" {dvo:.2f}")
