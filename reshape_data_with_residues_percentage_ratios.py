'''This script reshapes df with percentage ratios for each amino acid residue.'''

import pandas as pd
import os
import sys

res_file = sys.argv[1]
pdb_code = os.path.basename(res_file)[:4]
df = pd.read_csv(res_file)

aac_ratio = {}


for index, row in df.iterrows():
    chain = row['Chain']
    residue = row['Residue']
    ratio = row['Ratio']
    if chain not in aac_ratio:
        aac_ratio[chain] = {}
    aac_ratio[chain][residue] = aac_ratio[chain].get(residue, 0) + ratio

result_df = pd.DataFrame.from_dict(aac_ratio, orient='index').reset_index()
result_df.rename(columns={'index': 'Chain'}, inplace=True)
result_df.to_csv(f'{pdb_code}_individual_aac_ratios.csv', index=False)


