'''This script extracts ligand from protein pdb file.'''

from pymol import cmd
import sys
import os

def extract_first_ligand(input_file, output_file):
    cmd.load(input_file, "structure")
    
    ligands = cmd.get_model("not polymer").atom
    ligand_residues = set((atom.resn, atom.chain, atom.resi) for atom in ligands)
    
    if ligand_residues:
        sorted_ligands = sorted(ligand_residues, key=lambda x: ligands.index(next(atom for atom in ligands if (atom.resn, atom.chain, atom.resi) == x)))
        first_ligand = sorted_ligands[0]
        
    
        resn, chain, resi = first_ligand
        selection = f"resn {resn} and chain {chain} and resi {resi}"
        cmd.select("first_ligand", selection)
        cmd.save(output_file, "first_ligand")
    else:
        print(f"No ligands found in {input_file}.")
    
    
    cmd.delete("all")



input_file = sys.argv[1]
filename = os.path.basename(input_file).split('_')[0]
output_file = filename + '.pdb'

extract_first_ligand(input_file, output_file)