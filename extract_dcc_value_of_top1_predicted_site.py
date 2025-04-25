'''This script extracts top-1 dcc predictions for every protein.'''

import pandas as pd
import numpy as np
import json
import sys

cols = ['pocket', 'dcc']
df = pd.read_csv('dcc.txt', sep= ' ',names=cols, header=None)
dvo = df.iloc[0].at['dcc']

new_df = pd.DataFrame({'dcc': [dvo]})
new_df.to_csv('dcc_top1.csv', index=False)
