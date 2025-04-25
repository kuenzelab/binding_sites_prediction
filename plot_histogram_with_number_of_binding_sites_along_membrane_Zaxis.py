'''This script builds histogram plot showcasing the number of binding sites along the membrane Z-axis.'''

import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import numpy as np

df = pd.read_excel('filename.xlsx')

num_bins = 1 + int(np.log2(len(df)))

my_bins = [-21.83 + i * ((13.74 - (-21.83)) / 6) for i in range(7)]  #gpcr

max_bin_value = max(abs(min(my_bins)), abs(max(my_bins)))
symmetric_bins = np.linspace(-max_bin_value, max_bin_value, len(my_bins))
extended_bins = np.linspace(-25, 25, len(symmetric_bins))

plt.figure(figsize=(10, 6))
ax = sns.histplot(df, y='z_dist', hue='family',multiple="stack", bins=symmetric_bins) 

ytick_range = extended_bins 
ax.set_yticks(ytick_range)
ax.set_yticklabels([f"{int(x)}" for x in ytick_range], fontsize=20)
ax.set_ylabel("Ligand position relative\n to Z=0, Å", fontsize=26)
ax.yaxis.set_label_position("right")
ax.set_xlabel("Number of structures", fontsize=26)
ax.set_ylim(-26, 26)
plt.xticks(np.arange(0, 20, 1),size=20)


dark_colors = ['#000075', '#000000']

for container in ax.containers:
    for patch, label in zip(container.patches, ax.bar_label(container, fmt='%d', label_type='center', size=18, weight='bold')):
        if patch.get_width() == 0:  # omit labels for zero counts
            label.set_visible(False)
        face_color_hex = mcolors.to_hex(patch.get_facecolor())
        if face_color_hex in dark_colors:
            label.set_color('white')

plt.tight_layout()

sns.move_legend(ax, "upper left", bbox_to_anchor=(1.1, 1.1), fontsize=20)
plt.setp(ax.get_legend().get_title(), fontsize='20')
plt.savefig('family_vs_zcoord.png', dpi=600, bbox_inches='tight')