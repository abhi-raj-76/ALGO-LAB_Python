#Remove punctuation and special symbols (anything except letters, numbers, underscores and spaces) from the tweet column
import pandas as pd
tweet = ['Hello World!', 'Python is #1', 'Data Science @ AI']
data = {'Tweets': tweet}
df = pd.DataFrame(data) 
df['Cleaned'] = df['Tweets'].str.replace(r"[^\w\s]","", regex=True)    
print(df)
