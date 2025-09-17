import pandas as pd
series = pd.Series([2,3,4,1,2])
print(series)
print(series.values)
print(series.index)

series1 = pd.Series(['animal','fruit','animal'], index=['cat','apple','lion'])   
print(series1)
print(series1.index)

t = pd.Series({'animal':1,'fruit':2,})
series1.map(t)
print(series1)