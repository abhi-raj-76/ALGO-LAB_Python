import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import seaborn as sns

data = pd.read_csv("iris.csv")

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

species = data['species'].unique()
colors = sns.color_palette('Set1', n_colors=len(species))

for i, specie in enumerate(species):
    subset = data[data['species'] == specie]
    ax.scatter(subset['sepal_length'], subset['sepal_width'], subset['petal_length'],
               color=colors[i], label=specie, s=50)

ax.set_xlabel('Sepal Length (cm)')
ax.set_ylabel('Sepal Width (cm)')
ax.set_zlabel('Petal Length (cm)')
ax.set_title('3D Scatter Plot of Iris Dataset', fontsize=14)
ax.legend(title='Species')
plt.tight_layout()
plt.savefig('3d_scatter_iris.png', dpi=300, bbox_inches='tight')
plt.close()
