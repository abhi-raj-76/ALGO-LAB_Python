import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

data = pd.read_csv("iris.csv")

plt.figure(figsize=(10, 6))
sns.violinplot(x='species', y='sepal_width', data=data, palette='Set3', inner='box')
plt.title('Violin Plot of Sepal Width by Species', fontsize=14)
plt.xlabel('Species', fontsize=12)
plt.ylabel('Sepal Width (cm)', fontsize=12)
plt.tight_layout()
plt.savefig('violinplot_sepal_width_by_species.png', dpi=300, bbox_inches='tight')
plt.close()
