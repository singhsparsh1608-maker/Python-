import pandas as pd

#csv
df = pd.read_csv(
r'/Users/sparshsingh/Desktop/JOB/REDOING/PYTHON/material for pandas/countries of the world.csv')
print(df)


#text
df = pd.read_csv(
r'/Users/sparshsingh/Desktop/JOB/REDOING/PYTHON/material for pandas/countries of the world.txt'
    ,sep='\t')
print(df)
import pandas as pd

pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 2000)
pd.set_option('display.max_colwidth', None)


#json
df = pd.read_json(
    r'/Users/sparshsingh/Desktop/JOB/REDOING/PYTHON/material for pandas/json_sample.json'
).T.iloc[:, 0].apply(pd.Series)
print(df)


import pandas as pd
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 2000)
pd.set_option('display.max_colwidth', None)

#excel
df = pd.read_excel(r'/Users/sparshsingh/Desktop/JOB/REDOING/PYTHON/material for pandas/world_population_excel_workbook.xlsx')
print(df)

#to see the other sheet in same excel file
df = pd.read_excel(r'/Users/sparshsingh/Desktop/JOB/REDOING/PYTHON/material for pandas/world_population_excel_workbook.xlsx',sheet_name='Sheet1')
print(df)

import pandas as pd
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 2000)
pd.set_option('display.max_colwidth', None)
print(df)

#to get basic info
df.info()

#to know rows and col
print(df.shape)

#to see top 10
print(df.head(10))

#to see bottom 10
print(df.tail(10))

#to see a single column
print(df['Rank'])

#to see a col with a particular thing
print(df.loc[224])

#to see on the basis of integer
print(df.iloc[2])





