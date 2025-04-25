'''This script gets the exponential function of the negative dcc value divided by ten to fit it in the range between 0 to 1 for distribution plots.'''

import pandas as pd
import numpy as np

input_file = 'dcc_top1.csv'
output_file = 'dcc_exp_top1.csv'

df = pd.read_csv(input_file, header=None)


df_new = pd.DataFrame(np.exp(-df[0]/10))


df_new.to_csv(output_file, index=False, header=False)