import pandas as pd
import numpy as np

df=pd.read_csv('dirty_cafe_sales.csv')
print("_______________________________info______________________________________")
print(df.info())


print("_______________________________missing values______________________________________")
print(df.isna().sum())



df=df.replace(['ERROR' , 'UNKNOWN', ''] , np.nan)
df['Price Per Unit']=pd.to_numeric(df['Price Per Unit'] , errors='coerce')
df['Price Per Unit']=df['Price Per Unit'].fillna(df.groupby('Item')['Price Per Unit'].transform('mean'))

df['Total Spent']=pd.to_numeric(df['Total Spent'] , errors='coerce')
df['Quantity']=df['Quantity'].fillna(df['Total Spent']/df['Price Per Unit'])


df['Quantity']=df['Quantity'].fillna(1)
df['Quantity']=pd.to_numeric(df['Quantity'] , errors='coerce')
df['Total Spent']=df['Total Spent'].fillna(df['Quantity']*df['Price Per Unit'])

df.dropna(subset=['Item'] , inplace=True)
print(df[df['Total Spent'].isna()])

df['Payment Method']=df['Payment Method'].fillna('UNKNOWN')
df['Location']=df['Location'].fillna('UNKNOWN')
df['Transaction Date']=df['Transaction Date'].ffill()
df['Transaction Date']=pd.to_datetime(df['Transaction Date'] , errors='coerce')
df.to_csv('dirty_cafe_sales.csv', index=False)
print("_________________________________________dataset__________________________________________")
print(df)