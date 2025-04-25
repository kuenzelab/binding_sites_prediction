'''This script builds horizontal barplots to compare success rates of binding site prediction methods.'''

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sn

df = pd.read_csv('filename.csv')
df.set_index('Method', inplace=True)
df = df.iloc[::-1]

ax = df.plot(kind='barh', stacked=True, color=['steelblue', 'orange', 'seagreen', 'brown'], edgecolor = 'black',width=0.8, figsize=(10, 6))
plt.ylabel(' ', fontsize=17)
plt.xlabel('Success rate, %', fontsize=26)
plt.xticks(size=22)
plt.yticks(size=26)
plt.title('GPCR, DCC', fontsize=26)
plt.legend(title='Top-n',title_fontsize=15, fontsize=14.5)
plt.tight_layout()
plt.savefig('barh_gpcr_dcc.png', dpi=600)