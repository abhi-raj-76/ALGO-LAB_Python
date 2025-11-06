# visualize the number of students in 5 different classes using a bar chart add labels above each bar
import matplotlib.pyplot as plt

classes = ['Class A', 'Class B', 'Class C', 'Class D', 'Class E']
students = [30, 25, 28, 35, 40]

plt.bar(classes, students)

for i, v in enumerate(students):
    plt.text(i, v + 1, str(v), ha='center')

plt.title('Number of Students in Each Class')
plt.xlabel('Classes')
plt.ylabel('Number of Students')
plt.show()
# save the plot as a PNG file
plt.savefig('class_students.png')