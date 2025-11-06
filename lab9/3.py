#Remove numbers from the tweet column, keeping only letters and spaces.
import pandas as pd
tweet = ['Hello World 2023', 'Python 3 is #1', 'Data Science @ AI 101']
data = {'Tweets': tweet}
df = pd.DataFrame(data)
df['Cleaned'] = df['Tweets'].str.replace(r"\d+", "", regex=True)    
print(df)   