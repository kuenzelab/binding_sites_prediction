'''This script builds violin plots showing distribution of DCC/DVO values across binding site prediction methods/ligand properties.'''

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('filename.csv')

medians = df.median()

plt.figure(figsize=(13, 6))
ax=sns.violinplot(data=df, inner="box", linewidth=1, density_norm='width',cut=0, orient='h')

x_offset = -0.01
y_offset = -0.15
for i, median in enumerate(medians):    
    ax.scatter(median, i, color='yellow', s=40, marker='o', zorder=2)
    plt.text(median + x_offset, i + y_offset, f'{median:.2f}', 
             verticalalignment='center', size=20, color='black', weight='demibold')


plt.title(' ', fontsize=26)
plt.xlabel("TPSA, Å²", fontsize=26)
plt.ylabel(" ", fontsize=26)
plt.yticks(fontsize=26)
plt.xticks(fontsize=22)


plt.savefig('lig_tpsa.png', dpi=600,pad_inches = 0, bbox_inches='tight')