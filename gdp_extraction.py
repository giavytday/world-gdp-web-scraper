import numpy as np
import pandas as pd
import warnings

# Suppress warnings to keep the output clean
def warn(*args, **kwargs):
    pass
warnings.warn = warn
warnings.filterwarnings('ignore')

# 1. Extraction: Get data from the web
URL = "https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)"
tables = pd.read_html(URL)
df = tables[3] # The GDP table is at index 3

# 2. Cleaning: Select only the data we need
df.columns = range(df.shape[1]) # Temporarily name columns 0, 1, 2...
df = df[[0, 2]]                  # Keep only Country and GDP
df = df.iloc[1:11, :]            # Keep top 10 rows (skipping the header)
df.columns = ['Country', 'GDP (Million USD)'] # Assign readable names

# 3. Transformation: Convert units and format
df['GDP (Million USD)'] = df['GDP (Million USD)'].astype(int)
df[['GDP (Million USD)']] = df[['GDP (Million USD)']] / 1000
df[['GDP (Million USD)']] = np.round(df[['GDP (Million USD)']], 2)

# Rename the column to reflect the new Billion unit
df = df.rename(columns={'GDP (Million USD)': 'GDP (Billion USD)'})

# 4. Loading: Save the final result
df.to_csv('./Largest_economies.csv', index=False)

print("Success! The top 10 economies have been saved to Largest_economies.csv")
print(df)