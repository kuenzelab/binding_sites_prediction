'''This script calculates percentage ratio of each individual amino acid in a given protein for each protein chain.'''

import pandas as pd
import os
import sys

res_file = sys.argv[1]
pdb_code = os.path.basename(res_file)[:4]
df = pd.read_csv(res_file)

residue_counts = df.groupby(['Chain', 'Residue']).size().reset_index(name='Count')

dfs = []
for chain in residue_counts['Chain'].unique():
    chain_df = residue_counts[residue_counts['Chain'] == chain]
    total_residues = chain_df['Count'].sum()
    residue_unique = chain_df.groupby('Residue')['Count'].sum()
    residue_composition = residue_unique / total_residues
    result_df = pd.DataFrame({
        'Chain': [chain] * len(residue_composition),
        'Residue': residue_composition.index,
        'Ratio': residue_composition.values
    })
    dfs.append(result_df)
final_df = pd.concat(dfs, ignore_index=True)
final_df.to_csv(f'{pdb_code}_residue_ratios.csv', index=False)
