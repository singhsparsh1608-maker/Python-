import pandas as pd
df=pd.read_csv(r'/Users/sparshsingh/Desktop/JOB/REDOING/PYTHON/material for pandas/P4/Flavors.csv')
print(df)

#GROUP BY AND DOING MEDIAN FOR NUMERIC VALUES ONLY
T = df.groupby('Base Flavor')
print(df.groupby('Base Flavor').median(numeric_only=True))

print(df.groupby('Base Flavor').count())

print(df.groupby('Base Flavor').min())

print(df.groupby('Base Flavor').sum(numeric_only=True))

#USING AGG ON ONE COLUMN
print(df.groupby('Base Flavor').agg({
    'Flavor Rating': ['median','count','min','sum']
}))

#TWO AGG COL
print(df.groupby('Base Flavor').agg({
    'Flavor Rating': ['median','count','min','sum'],
    'Texture Rating': ['median','count','min','sum']
}))

T = df.groupby(['Base Flavor','Liked']).min(numeric_only=True)
print(T)



