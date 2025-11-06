# Remove extra spaces so that multiple consecutive spaces become a single space.
import pandas as pd
tweet = ['Hello   World', 'Python    is  #1', 'Data   Science   @   AI']
data = {'Tweets': tweet}    
df = pd.DataFrame(data) 
df['Cleaned'] = df['Tweets'].str.replace(r"\s+", " ", regex=True).str.strip()
print(df)