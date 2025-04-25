'''This script performs DBSCAN clustering of GRaSP predictions (positive residues) and outputs clusters and noise residues as individual pdb files'''

import pandas as pd
import numpy as np
from Bio import PDB
from sklearn.cluster import DBSCAN
import sys
import os
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

csv_file = sys.argv[1]  
df = pd.read_csv(csv_file) 
pdb_code = os.path.splitext(os.path.basename(csv_file))[0].split("_")[0]
output_pdb = f"{pdb_code}_clustered.pdb"



df = df[df['prediction'] == 1]


binding_residues = []
for entry in df['res_name']:
    parts = entry.split('_')  
    if len(parts) == 4:
        pdb_id, chain, resname, resnum = parts
        binding_residues.append((chain, resname, int(resnum)))


pdb_file = sys.argv[2]  
structure = PDB.PDBParser(QUIET=True).get_structure("protein", pdb_file)

residue_coords = []
residue_info = []  

for model in structure:
    for chain in model:
        for residue in chain:
            res_id = (chain.id, residue.resname, residue.id[1])
            if res_id in binding_residues:
                if "CA" in residue: 
                    residue_coords.append(residue["CA"].coord)
                    residue_info.append((chain.id, residue.resname, residue.id[1], residue))

if len(residue_coords) == 1:
    print(f"only one binding residue found: {pdb_code}")
    output_structure = PDB.Structure.Structure("output")
    model = PDB.Model.Model(0)
    output_structure.add(model)
    
    chain_id, resname, resnum, residue = residue_info[0]
    new_chain = PDB.Chain.Chain(chain_id) 
    model.add(new_chain)
    new_chain.add(residue)
    
    io = PDB.PDBIO()
    io.set_structure(output_structure)
    io.save(output_pdb)
    print(f"saved single residue to {output_pdb}")
    sys.exit() 

residue_coords = np.array(residue_coords)



eps =8 # maximum distance between residues considered as a pocket
min_samples = 2  # minimum number of residues to constitute a pocket

clustering = DBSCAN(eps=eps, min_samples=min_samples, metric="euclidean").fit(residue_coords)
cluster_labels = clustering.labels_  # -1 means noise (outliers)

# noise check
num_noise = np.sum(cluster_labels == -1)
print(f"Total residues: {len(cluster_labels)}, Noise residues: {num_noise}")


noise_structure = PDB.Structure.Structure("noise")
model = PDB.Model.Model(0)
noise_structure.add(model)

chains_dict = {}

for (chain_id, resname, resnum, residue), label in zip(residue_info, cluster_labels):
    if label == -1:
        if chain_id not in chains_dict:
            new_chain = PDB.Chain.Chain(chain_id)
            model.add(new_chain)
            chains_dict[chain_id] = new_chain
        chains_dict[chain_id].add(residue)

noise_output_pdb = f"{pdb_code}_noise_residues.pdb"
io = PDB.PDBIO()
io.set_structure(noise_structure)
io.save(noise_output_pdb)
print(f"Saved noise residues to {noise_output_pdb}")


unique_clusters, counts = np.unique(cluster_labels[cluster_labels != -1], return_counts=True)
if len(unique_clusters) == 0:
    print(f"no high-density cluster found for {pdb_code}.")
    sys.exit(1)

for cluster in unique_clusters:
    
    output_structure = PDB.Structure.Structure(f"cluster_{cluster}")
    model = PDB.Model.Model(0)
    output_structure.add(model)

    chains_dict = {}

    
    for (chain_id, resname, resnum, residue), cluster_label in zip(residue_info, cluster_labels):
        if cluster_label == cluster:
            if chain_id not in chains_dict:
                new_chain = PDB.Chain.Chain(chain_id) 
                model.add(new_chain)
                chains_dict[chain_id] = new_chain
            chains_dict[chain_id].add(residue)

    
    cluster_output_pdb = f"{pdb_code}_cluster_{cluster}.pdb"
    io = PDB.PDBIO()
    io.set_structure(output_structure)
    io.save(cluster_output_pdb)
