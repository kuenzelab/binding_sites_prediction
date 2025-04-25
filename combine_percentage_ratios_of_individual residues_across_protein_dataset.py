'''Thi script combines amino acid percentage ratios for the whole given protein dataset.'''

import pandas as pd
import os
import sys

def process_files(input_dir, output_file):
    amino_acids = ['ALA', 'ILE', 'LEU', 'MET', 'PHE', 'TRP', 'TYR', 'VAL', 'ARG', 'HIS', 'LYS', 'ASP', 'GLU', 'SER', 'THR', 'ASN', 'GLN', 'CYS', 'GLY', 'PRO']
    data_frames = []
    for file_name in os.listdir(input_dir):
        if file_name.endswith('.csv') and file_name != os.path.basename(output_file):
            file_path = os.path.join(input_dir, file_name)
            df = pd.read_csv(file_path)
            
            row = df.iloc[0]
            chain = row['Chain']
            new_row = {aa: 0 for aa in amino_acids}
            new_row['Chain'] = chain
            for aa in amino_acids:
                if aa in df.columns:
                    new_row[aa] = row.get(aa, 0)
            data_frames.append(pd.DataFrame([new_row]))

    final_df = pd.concat(data_frames, ignore_index=True)
    final_df.to_csv(output_file, index=False)

output_file = 'ind_concatenated.csv'
input_directory = '.'
process_files(input_directory, output_file)