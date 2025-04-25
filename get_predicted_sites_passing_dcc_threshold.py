'''This script gets the predicted pocket names that passed the threshold of dcc <= 4.0'''

import pandas as pd
import json
import sys

cols = ['pocket', 'dcc']
df = pd.read_csv('dcc.txt', sep= ' ',names=cols, header=None)


passed_df = df[df['dcc'] <= 4.0]
passed_df.to_csv('dcc_passed.csv', index=False, header=['pocket', 'dcc'])


