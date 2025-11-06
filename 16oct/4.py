# draw a horizontal bar chart showing the population of different countries
import matplotlib.pyplot as plt

countries = ['USA', 'China', 'India', 'Brazil', 'Russia']
population = [331, 1439, 1380, 213, 146]

plt.barh(countries, population)
plt.title('Population of Different Countries')
plt.xlabel('Population (in millions)')
plt.ylabel('Countries')
plt.show()  
# save the plot as a PNG file
plt.savefig('country_population.png')