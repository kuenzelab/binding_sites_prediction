'''This script builds barplot to compare method performance on different datasets.'''

import pandas as pd
import seaborn as sns
sns.set_theme(style="whitegrid")
import matplotlib.pyplot as plt

df = pd.read_csv('nethod_filename.csv')

bar_plot = sns.catplot(
    data=df, kind="bar",
    x="Top-n", y="Success rate, %", hue="Dataset", palette='Dark2')# palette="tab10" for datasets, 'Dark2' for method
plt.title('ConCavity', fontsize=26)
plt.xticks(fontsize=20,rotation=30)
plt.yticks(np.arange(0,100,10),fontsize=20)
plt.xlabel(" ", fontsize=26)
plt.ylabel("Success rate,%", fontsize=26)
legend = bar_plot.legend
legend.set_title('Dataset', prop={'size': 15})
for text in legend.get_texts():
    text.set_fontsize(14.5)
legend.set_bbox_to_anchor((1.05, 0.7))

plt.savefig('method.png',dpi=600,pad_inches = 0, bbox_inches='tight')