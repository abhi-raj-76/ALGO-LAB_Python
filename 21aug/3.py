import pandas as pd

series_a = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
series_b = pd.Series([5, 6, 7], index=['a', 'b', 'c'])

result = series_a + series_b
print(result)