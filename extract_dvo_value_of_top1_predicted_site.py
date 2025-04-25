'''This script extracts top-1 dvo predictions for every protein.'''

import pandas as pd
import numpy as np
import json
import sys

cols = ['pocket', 'dvo']
df = pd.read_csv('dvo_lig.txt', sep= ' ',names=cols, header=None)
dvo = df.iloc[0].at['dvo']

new_df = pd.DataFrame({'dvo': [dvo]})
new_df.to_csv('dvo_top1_lig.csv', index=False)
