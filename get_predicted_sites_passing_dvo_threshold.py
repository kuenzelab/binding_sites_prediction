'''This script gets the predicted pocket names that passed the threshold of dvo >= 0.2'''

import pandas as pd
import numpy as np
import json
import sys

cols = ['pocket', 'dvo']
df = pd.read_csv('dvo_lig.txt', sep= ' ',names=cols, header=None)


passed_df = df[df['dvo'] >= 0.2]
passed_df.to_csv('dvo_passed_lig.csv', index=False, header=['pocket', 'dvo'])


