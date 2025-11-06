# generate 200 random exam scores (0-100) and display  them using a histogram with 10 bins
import matplotlib.pyplot as plt
import numpy as np  

scores = np.random.randint(0, 101, 200)

plt.hist(scores, bins=10, edgecolor='black')
plt.title('Distribution of Exam Scores')
plt.xlabel('Scores')
plt.ylabel('Number of Students')
plt.show()
# save the plot as a PNG file
plt.savefig('exam_scores_distribution.png') 