'''This script calculates ligand properties with rdkit.'''

import os
import pandas as pd
from rdkit import Chem
from rdkit.Chem import Descriptors
from rdkit.Chem import Crippen


ligand_dir = './ligand_dir/'
output_file = './ligand_properties.csv'

data = []

for filename in os.listdir(ligand_dir):
    if filename.endswith('.pdb'):
        file_path = os.path.join(ligand_dir, filename)
        mol = Chem.MolFromPDBFile(file_path)
        if mol is None:
            print(f"Could not read molecule from {filename}")
            continue

        logp = Descriptors.MolLogP(mol)  
        tpsa = Descriptors.TPSA(mol)    
        h_don = Descriptors.NumHDonors(mol) 
        h_acc = Descriptors.NumHAcceptors(mol) 
        polar_atoms = sum(1 for atom in mol.GetAtoms() if atom.GetAtomicNum() in [7, 8])  
        mw = Descriptors.MolWt(mol)
        
    
        ligand_data = {
            'Ligand': filename,
            'LogP': logp,
            'TPSA': tpsa,
            'H_Donors': h_don,
            'H_Acceptors': h_acc,
            'Polar_Atoms': polar_atoms,
            'MW': mw
        }
        
        data.append(ligand_data)


df = pd.DataFrame(data)
df.to_csv(output_file, index=False)
