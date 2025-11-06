#1. A) Create the list of string and assign it to a variable.
#   B) Convert the list to dataframe.
#   C)Apply lowering on a dataframe

import pandas as pd
import numpy as np      
data = ['A', 'B', 'C', 'D', 'E']
df = pd.DataFrame(data, columns=['Letters'])
df['Lowercase'] = df['Letters'].str.lower()
print(df)   