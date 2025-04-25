'''This script builds violin plots showcasing distribution of residues conservation scores.'''

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

df1 = pd.read_csv('consurf_binding.txt', header=None, names=['consurf'])
df2 = pd.read_csv('consurf_nonbinding.txt', header=None, names=['consurf'])

median_df1 = df1.median()
median_df2 = df2.median()

palette = sns.color_palette("Paired")
colors = [palette[0], palette[1]]

def prepare_violin_data(df, label):
    group_counts = df['consurf'].value_counts().sort_index()
    violin_data = []
    for value, count in group_counts.items():
        violin_data.extend([value] * int(count))
    return pd.DataFrame({'ConSurf conservation score': violin_data, 'Residue Type': label})


violin_df1 = prepare_violin_data(df1, 'Binding\nresidues')
violin_df2 = prepare_violin_data(df2, 'Non-binding\nresidues')

sns.set_style('white')
plt.figure(figsize=(10, 6))
ax1 = sns.violinplot(x='ConSurf conservation score', y='Residue Type', data=violin_df1, palette=[colors[0]], cut=0,linewidth=0.9, edgecolor='black')
ax2 = sns.violinplot(x='ConSurf conservation score', y='Residue Type', data=violin_df2, palette=[colors[1]], cut=0, bw=0.25, linewidth=0.9, edgecolor='black')

for i, median in enumerate(median_df1):    
    ax1.scatter(median, i, color='white', s=40, marker='o', zorder=2)
    
for i, median in enumerate(median_df2):    
    ax2.scatter(median, i+1, color='white', s=40, marker='o', zorder=2)


plt.title("GPCR", fontsize=26)
plt.xlabel('ConSurf conservation score', fontsize=26)
plt.ylabel(' ', fontsize=20)
plt.xticks(fontsize=22)
plt.yticks(fontsize=26)


plt.savefig('consurf_gpcr.png', dpi=600,pad_inches = 0, bbox_inches='tight')