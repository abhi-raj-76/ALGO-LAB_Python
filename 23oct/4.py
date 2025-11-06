import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("iris.csv")

sns.pairplot(data, hue='species', palette='Set2')
plt.savefig('pairplot_iris.png', dpi=300, bbox_inches='tight')
plt.close()
