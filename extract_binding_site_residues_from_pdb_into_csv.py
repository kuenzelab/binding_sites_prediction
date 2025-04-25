'''This script extracts residues 4.0 Angstroms away from the bound ligand in a csv file.'''

from Bio.PDB import PDBParser, NeighborSearch
from Bio.PDB.PDBIO import PDBIO
from Bio.PDB.PDBIO import Select
import sys
import os
import csv

class ResidueSelector(Select):
    def __init__(self, nearby_residues):
        self.nearby_residues = nearby_residues

    def accept_model(self, model):
        return True

    def accept_chain(self, chain):
        return True

    def accept_residue(self, residue):
        return residue in self.nearby_residues
    
    def accept_atom(self, atom):
        return True

def extract_residues_near_ligand(protein_pdb_path, ligand_pdb_path, distance_cutoff=4.0):
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure('protein', protein_pdb_path)

    ligand_structure = parser.get_structure('ligand', ligand_pdb_path)

    ligand_coords = [atom.get_coord() for atom in ligand_structure.get_atoms()]

    ns = NeighborSearch(list(structure.get_atoms()))

    nearby_residues = set()
    for coord in ligand_coords:
        nearby_residues.update(ns.search(coord, distance_cutoff, level='R'))

    return nearby_residues

def save_residues_to_csv(residues, output_csv_path):
    with open(output_csv_path, 'w', newline='') as csvfile:
        fieldnames = ['Chain', 'Residue', 'Residue ID']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for residue in residues:
            writer.writerow({'Chain': residue.get_full_id()[2],
                             'Residue': residue.get_resname(),
                             'Residue ID': residue.get_id()[1]})

if __name__ == "__main__":
    pocket_pdb_file = sys.argv[1]
    ligand_pdb_file = sys.argv[2]
    pdb_code = os.path.basename(pocket_pdb_file)[:4]
    output_csv = pdb_code + "_residues.csv"

    nearby_residues = extract_residues_near_ligand(pocket_pdb_file, ligand_pdb_file)
    save_residues_to_csv(nearby_residues, output_csv)