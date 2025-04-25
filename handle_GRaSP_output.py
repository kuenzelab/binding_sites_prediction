'''This script extracts binding sites reidues from the GRaSP csv output and combines them in one pdb file.'''

from Bio import PDB
import pandas as pd
import sys
import os

csv_file = sys.argv[1]
df = pd.read_csv(csv_file)

residues = df[df['prediction'] == 1]['res_name']

protein = sys.argv[2]
protein_name = os.path.splitext(os.path.basename(protein))[0]
structure = PDB.PDBParser(QUIET=True).get_structure('protein', protein)


output_pdb = protein_name[:4] + '_grasp.pdb'
output_structure = PDB.Structure.Structure('output')

for model in structure:
    new_model = PDB.Model.Model(model.id)
    output_structure.add(new_model)
    for chain in model:
        new_chain = PDB.Chain.Chain(chain.id)
        new_model.add(new_chain)
        for residue in chain:
            chain_id = chain.id
            resname = residue.resname
            res_number = residue.id[1]
            strings = [protein_name[:4], chain_id, resname, str(res_number)]
            csv_name = '_'.join(strings)
            if csv_name in residues.values:
                new_chain.add(residue)

io = PDB.PDBIO()
io.set_structure(output_structure)
io.save(output_pdb)