import pandas as pd
from pandas.core.common import not_none

df=pd.read_csv(r'/Users/sparshsingh/Desktop/JOB/REDOING/PYTHON/material for pandas/world_population.csv')
print(df)


#TO SET A COL AS INDEX
df=pd.read_csv(r'/Users/sparshsingh/Desktop/JOB/REDOING/PYTHON/material for pandas/world_population.csv',index_col="Country")
print(df)

#TO RESET OR UNDO
df.reset_index(inplace=True)
print(df)

#another way to set one or multiple index and inplace is used to say nomore use of col as index
df.set_index('Country', inplace=True)
print(df)


df.reset_index(inplace=True)
print(df)

#MULTIPLE INDEXES MEANS APPLYING MORE THAN ONE INDEX
df.set_index(['Continent','Country'] ,inplace=True)
print(df)

#TO SORT
df.sort_index(inplace=True)


pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
print(df)

#2 WAY OR ASC AND DEC
df.reset_index(inplace=True)

df.set_index(['Continent','Country'] ,inplace=True)
print(df)

#TO SORT
df.sort_index(inplace=True)


pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)

df.sort_index(ascending=[False,True],inplace=True)
print(df)





