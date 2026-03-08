#merge,join and concatenate
#how='inner' means intersection
#how='outer' means union
#how= 'left' means pehla wala
#how='right' means second wala

import pandas as pd
df1 = pd.read_csv(r'/Users/sparshsingh/Desktop/JOB/REDOING/PYTHON/material for pandas/P5/LOTR.csv')
print(df1)

df2 = pd.read_csv(r'/Users/sparshsingh/Desktop/JOB/REDOING/PYTHON/material for pandas/P5/LOTR 2.csv')
print(df2)

#merging and those get merged that are similar
print(df1.merge(df2))

#merging by specifing what to merge onto
print(df1.merge(df2, how='inner', on = ['FellowshipID','FirstName']))

#seeing all other types
print(df1.merge(df2, how='outer'))

print(df1.merge(df2, how='left'))

print(df1.merge(df2, how='right'))

#in cross it comes each value of both on which the merge is happening
print(df1.merge(df2, how='cross'))


##### -- JOIN -- it aint got defaults like merge so we have to specify things -- use join when indexes
#### -- gives same as merge like this
df4 = df1.set_index('FellowshipID').join(df2.set_index('FellowshipID'), lsuffix = '_Left' , rsuffix = '_Right')
print(df4)

##sepcifing type of join same as merge just in the end with how same as merge
df5 = df1.set_index('FellowshipID').join(df2.set_index('FellowshipID'), lsuffix = '_Left' , rsuffix = '_Right', how= 'outer')
print(df5)


###CONCATENATE
# -- one above another
L1=pd.concat([df1,df2])
print(L1)

##to specify on the basis of what column
L1=pd.concat([df1,df2],axis=1)
print(L1)