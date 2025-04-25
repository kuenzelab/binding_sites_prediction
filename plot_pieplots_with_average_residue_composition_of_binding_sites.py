'''This script builds pie plots showcasing average amino acid type composition of the binding sites.'''

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
import matplotlib.colors as mcolors
import matplotlib.patches as patches
import numpy as np

def get_shades(color, num_shades):
    base_color = mcolors.to_rgba(color)
    shades = []
    
    for i in range(num_shades):
        # factor for color blending
        factor = 0.4 + 0.3 * (0.7 - i / (num_shades - 1))
        
        random_variation = 0.05 * (i / (num_shades - 1))
        new_color = tuple(
            min(max(factor * channel + (1 - factor) * 1.0 + random_variation, 0), 1) for channel in base_color[:3]
        ) + (base_color[3],)
        shades.append(new_color)
    return shades

df = pd.read_csv('filename.csv')
df = df.fillna(0)

averages = df.mean()

groups = {
    'hydrophobic': ['A', 'V', 'L', 'M', 'I'],
    'aromatic': ['F', 'W', 'Y', 'H'],
    'charged': ['K', 'R', 'D', 'E'],
    'polar': ['S', 'T', 'N', 'Q'],
    'other': ['C', 'G', 'P']
}

group_sums = {group: sum(averages[aa] for aa in amino_acids) for group, amino_acids in groups.items()}

base_colors = {
    'hydrophobic': 'red',
    'aromatic': 'blue',
    'charged': 'green',
    'polar': 'orange',
    'other': 'grey'
}

fig, ax = plt.subplots(figsize=(6, 6))
main_labels = list(group_sums.keys())
main_ratios = list(group_sums.values())
main_colors = ['none'] * len(main_labels)  


wedges, _ = ax.pie(
    main_ratios,
    labels=['']*len(main_labels),
    colors=main_colors,
    startangle=140,
    radius=1.0,
    wedgeprops=dict(width=0.4, edgecolor='none')
)

for i, wedge in enumerate(wedges):
    angle = (wedge.theta1 + wedge.theta2) / 2
    x = 1.25 * np.cos(np.deg2rad(angle))
    y = 1.17 * np.sin(np.deg2rad(angle))
    
    percentage = f"{main_ratios[i] / sum(main_ratios) * 100:.0f}%" 
    ax.text(x, y, f'{main_labels[i]}\n({percentage})', ha='center', va='center', fontsize=18, color='black')


for i, (group, color) in enumerate(base_colors.items()):
    avg_values = [averages[aa] for aa in groups[group]]
    shades = get_shades(color, len(avg_values))
    
    
    wedge = wedges[i]
    start_angle = wedge.theta1
    end_angle = wedge.theta2
    total = sum(avg_values)
    
    current_angle = start_angle
    for j, value in enumerate(avg_values):
        slice_ratio = value / total
        slice_angle = (end_angle - start_angle) * slice_ratio
        
       
        wedge = patches.Wedge(
            center=(0, 0),
            r=1.0,  
            theta1=current_angle,
            theta2=current_angle + slice_angle,
            facecolor=shades[j],
            edgecolor='black', 
            linewidth=0.2
        )
        ax.add_patch(wedge)
        percentage_value = (value / sum(main_ratios)) * 100
        percentage = f"{percentage_value:.1f}%"
        if percentage_value > 0:
            mid_angle = current_angle + slice_angle / 2
            x = 0.7 * np.cos(np.deg2rad(mid_angle))
            y = 0.7 * np.sin(np.deg2rad(mid_angle))
        
            ax.text(x, y, f'{groups[group][j]}', ha='center', va='center', fontsize=14, color='black')

        current_angle += slice_angle

plt.axis('equal')
plt.title("Ion Channels", fontsize=20,x=0.55,y=1.11)
plt.savefig('ionch_bs.png', dpi=600,bbox_inches='tight')