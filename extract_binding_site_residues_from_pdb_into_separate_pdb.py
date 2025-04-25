'''This script extracts residues 4.0 Angstroms away from the bound ligand in a separate pdb file.'''

from Bio.PDB import PDBParser, NeighborSearch
from Bio.PDB.PDBIO import PDBIO
from Bio.PDB.PDBIO import Select
import sys
import os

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

def extract_residues_near_ligand(protein_pdb_path, ligand_pdb_path, output_pdb_path, distance_cutoff=4.0):
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure('protein', protein_pdb_path)
    ligand_structure = parser.get_structure('ligand', ligand_pdb_path)
    ligand_coords = [atom.get_coord() for atom in ligand_structure.get_atoms()]
    ns = NeighborSearch(list(structure.get_atoms()))
    nearby_residues = set()
    for coord in ligand_coords:
        nearby_residues.update(ns.search(coord, distance_cutoff, level='R'))

    io = PDBIO()
    io.set_structure(structure)
    io.save(output_pdb_path, ResidueSelector(nearby_residues))

pocket_pdb_file = sys.argv[1]
ligand_pdb_file = sys.argv[2]
pdb_code = os.path.basename(pocket_pdb_file)[:4]
output_pdb = pdb_code + "_res.pdb"
extract_residues_near_ligand(pocket_pdb_file, ligand_pdb_file, output_pdb)