'''This script renumbers residues to comply with the cleaned protein with the actual binding site.'''

import pandas as pd
import sys
import os

file_csv =  sys.argv[1]
filename = os.path.splitext(os.path.basename(file_csv))[0]
df = pd.read_csv(file_csv)

for i, row in df.iterrows():
    residues = df.at[i,'res_name']
    res = residues.split('_')[:3]
    res_number = int(residues.split('_')[3])
    res_number = i + 1
    res.append(str(res_number))
    new_res = '_'.join(res)
    df.at[i, 'res_name'] = new_res 

df.to_csv(filename + str('_new.csv'), index=False)