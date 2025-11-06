import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

data = pd.read_csv("iris.csv")

plt.figure(figsize=(10, 6))
sns.boxplot(x='species', y='sepal_length', hue='species', data=data, palette='Set2', legend=False)
plt.title('Boxplot of Sepal Length by Species', fontsize=14)
plt.xlabel('Species', fontsize=12)
plt.ylabel('Sepal Length (cm)', fontsize=12)
plt.tight_layout()
plt.savefig('boxplot_sepal_length_by_species.png', dpi=300, bbox_inches='tight')
plt.close()
