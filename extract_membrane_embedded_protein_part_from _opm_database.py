'''This script extracts membrane-embedded part of the given protein from OPM output.'''

from Bio import PDB
import sys
import os

pdb_file = sys.argv[1]
pdb_code = os.path.basename(pdb_file).split('.')[0][0:4]
output_pdb_file = pdb_code + "_membr_embed.pdb" 

parser = PDB.PDBParser(QUIET=True)
structure = parser.get_structure("complex", pdb_file)

dum_atoms = []

for model in structure:
    for chain in model:
        for residue in chain:
            if "DUM" in residue.resname:
                for atom in residue:
                    dum_atoms.append(atom.get_coord())

z_coords = [coord[2] for coord in dum_atoms]
min_z = min(z_coords)
max_z = max(z_coords)

#threshold for the bilayer region
thickness = 1.0 
bilayer_min = min_z - thickness / 2
bilayer_max = max_z + thickness / 2

io = PDB.PDBIO()
membrane_structure = PDB.Structure.Structure('membrane')


for model in structure:
    new_model = PDB.Model.Model(model.id)
    for chain in model:
        new_chain = PDB.Chain.Chain(chain.id)
        for residue in chain:
            if residue.get_resname() != 'DUM':
                for atom in residue:
                    if bilayer_min <= atom.get_coord()[2] <= bilayer_max:
                        new_chain.add(residue)
                        break
        new_model.add(new_chain)
    membrane_structure.add(new_model)



io.set_structure(membrane_structure)
io.save(output_pdb_file)