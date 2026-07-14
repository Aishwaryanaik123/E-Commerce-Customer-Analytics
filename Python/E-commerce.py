import pandas as pd
df = pd.read_csv("D:\\E-Commerce Customer Analytics\\Dataset\\Ecommerce_Customer_Analytics_Dataset.csv")
# print(df.head()) # returns top 5 rows in the dataset
# print(df.info()) # information about the columns in the dataset like int, obj, str, float...
# print(df.describe()) # it returns mean, median, std, ...

# #  Find the null values
# print(df.isnull().sum())

# Find the Duplicates values
print(df.duplicated().sum())

# if it has less duplicates
print(df.drop_duplicates(inplace=True))

# converts datetime if in case format has changed
df['OrderDate'] = pd.to_datetime(df['OrderDate'])
print(df.info())

df.to_csv(df.to_csv("cleaned_data.csv", index=False))
