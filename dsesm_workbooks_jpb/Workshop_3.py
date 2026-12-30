import pandas as pd
import numpy as np

# single column
pd.Series()

dictionary = {
    "location 1": 1269,
    "location 2": 1365,
    "location 3": 1290,
}

# Pandas uses numpy as backend, so math operations generally still work
s = pd.Series(dictionary)

print(s)

np.log(s)/s**.5

# Can no longer access data w/ numpy indexing

s[1] # throws warning/error
s.loc["location 1"] #works
s.loc[["location 1", "location 2"]] #multiple indexes

isinstance(s.index, pd.Index) #check if s is of type pd.Index

# Data frames

data = {
    "capacity": [1269, 1365, 1290],
    "type": ["PWR", "PWR", "PWR"],
    "start_year": [1989, 1988, 1988],
    "end_year": [np.nan, np.nan, np.nan]
}

df = pd.DataFrame(data, index=["Neckarwestheim", "Isar 2", "Emsland"])

df.T #is avaialble

df.min() #min of each column
print(df.mean(numeric_only = True))

df.describe()
