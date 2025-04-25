'''This script averages ligand properties values across dataset.'''

import pandas as pd

input_file = 'ligand_properties.csv'  
output_file = 'averaged_properties.csv'

df = pd.read_csv(input_file)
averages = df.loc[:, df.columns != 'Ligand'].mean()

averages_df = pd.DataFrame(averages).transpose()
averages_df.insert(0, 'Ligand', 'Average')

averages_df.to_csv(output_file, index=False)



