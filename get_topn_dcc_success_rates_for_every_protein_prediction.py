'''This script gets individual top-n dcc sucess rates for every protein predictions.'''

import pandas as pd
import numpy as np
import json
import sys

df = pd.read_csv(sys.argv[1])

top_1 = None
top_2 = None
top_3 = None
top_4 = None
top_5 = None
top_6 = None
top_7 = None

if (df['pocket'] == 'pocket0').any():
    top_1 = 100.0
if (df['pocket'] == 'pocket1').any():
    top_2 = 100.0
if (df['pocket'] == 'pocket2').any():
    top_3 = 100.0
if (df['pocket'] == 'pocket3').any():
    top_4 = 100.0
if (df['pocket'] == 'pocket4').any():
    top_5 = 100.0
if (df['pocket'] == 'pocket5').any():
    top_6 = 100.0
if (df['pocket'] == 'pocket6').any():
    top_7 = 100.0

data = {'top_n': ['top_1', 'top_2', 'top_3', 'top_4', 'top_5', 'top_6', 'top_7'], 'percentage': [top_1, top_2, top_3, top_4, top_5, top_6, top_7]}
df_new = pd.DataFrame(data)
df_new.to_csv('top_n_dcc.csv')

