'''This script extracts Consurf scores for every residue (binding + nonbinding surface residues).'''

from Bio.PDB import PDBParser
import numpy as np
import sys
import os

def parse_pdb_evolution_scores(pdb_file):
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure('protein', pdb_file)
    scores = {}
    for model in structure:
        for chain in model:
            if chain.get_id() == 'A':  
                for residue in chain:
                    if 'CA' in residue:
                        res_id = residue.get_id()
                        b_factor = residue['CA'].get_bfactor()
                        scores[res_id] = b_factor
                break 
    return scores


def parse_pdb_residues(pdb_file):
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure('protein', pdb_file)
    residues = set()
    for model in structure:
        for chain in model:
            if chain.get_id() == 'A':  
                for residue in chain:
                    res_id = residue.get_id()
                    residues.add(res_id)
                break  
    return residues


def convert_to_scale(b_factors):
    intervals = [
        (-1.368, -1.064),
        (-1.064, -0.760),
        (-0.760, -0.456),
        (-0.456, -0.152),
        (-0.152,  0.257),
        ( 0.257,  0.772),
        ( 0.772,  1.287),
        ( 1.287,  1.801),
        ( 1.801,  2.316)
    ]
    grades = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    graded_b_factors = {}
    for res_id, b_factor in b_factors.items():
        for i, (lower, upper) in enumerate(intervals):
            if lower <= b_factor < upper:
                graded_b_factors[res_id] = grades[i]
                break
        else:
            if b_factor >= intervals[-1][1]:
                graded_b_factors[res_id] = grades[-1]
    return graded_b_factors



def print_binding_site_scores(binding_site_residues, b_factors):
    for res_id in binding_site_residues:
        if res_id in b_factors:
            print(f"{b_factors[res_id]:.2f}")


def print_non_binding_site_scores(surf_residues, binding_site_residues, b_factors):
    non_binding_site_residues = surf_residues - binding_site_residues
    for res_id in non_binding_site_residues:
        if res_id in b_factors:
            print(f"{b_factors[res_id]:.2f}")


pdb_with_scores = sys.argv[1]
surface_residues_pdb = sys.argv[2]
binding_site_residues_pdb = sys.argv[3]
pdb_code = os.path.basename(pdb_with_scores)[:4]


evolution_scores = parse_pdb_evolution_scores(pdb_with_scores)



surface_residues = parse_pdb_residues(surface_residues_pdb)
binding_site_residues = parse_pdb_residues(binding_site_residues_pdb)


b_factors_1_to_9_scale = convert_to_scale(evolution_scores)


print_binding_site_scores(binding_site_residues, b_factors_1_to_9_scale)
print_non_binding_site_scores(surface_residues, binding_site_residues, b_factors_1_to_9_scale)