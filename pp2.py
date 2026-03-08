import pandas as pd
dt=pd.read_csv('/Users/sparshsingh/Desktop/JOB/REDOING/PYTHON/material for pandas/P2/world_population.csv')
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 2000)
pd.set_option('display.max_colwidth', None)
print(dt)

#to see columns according to a condition
print(dt[dt['Rank']<50])

#to see speciifc countries
specific_countries=['Brazil','Indonesia']
print(dt[dt['Country'].isin(specific_countries)])

#to see columns containing a particular word or letter in one row
print(dt[dt['Country'].str.contains('I')])
print(dt[dt['Country'].str.contains('United')])

#to set a particular row as index
DY=dt.set_index(['Country'])
print(DY)

#to see particular rows
dt2=dt.filter(items=['Country'])
print(dt2)
#with just a part of it
dt3=DY.filter(like ='United', axis=0)
print(dt3)

#ORDER BY
print(dt[dt['Rank']<50].sort_values(by='Rank'))
#ascending
print(dt[dt['Rank']<50].sort_values(by='Rank', ascending=False))
#des
print(dt[dt['Rank']<50].sort_values(by='Rank', ascending=True))
#ON MORE THAN ONE BASIS
print(dt[dt['Rank']<50].sort_values(by=['Rank','Country']))
print(dt[dt['Rank']<50].sort_values(by=['Rank','Country'], ascending=[False,True]))




