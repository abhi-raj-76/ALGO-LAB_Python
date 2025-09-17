#create  a dataframe from a dictionary
import pandas as pd
data = {
    'Name': ['John', 'Anna', 'Peter'],
    'Age': [28, 24, 35],
    'City': ['New York', 'Paris', 'Berlin']
}

df_dict = pd.DataFrame(data)
#a.extract column names
column_names = df_dict.columns.tolist()
print(column_names)
#extract rows names
row_names = df_dict.index.tolist()
print(row_names)