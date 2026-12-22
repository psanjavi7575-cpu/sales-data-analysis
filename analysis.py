#python libraries --1.pandas 2.numpy 3.matplotlib
#sales data analysis

import pandas as pd
data = pd.read_csv("sales_dataset_10_rows_7_columns.csv")
#checking the dataset
#print(data)
#csv file to DataFrame
df = pd.DataFrame(data)
#print(type(df))
# explore the dataset
# first 5 records
# print(df.head())
# last 5 records
# print(df.tail())
# dataset clear info
# print(df.info())
# tota;
# total records and columns
# print('dataset shape',df.shape)
# Dataset total columns
# print('Dataset columns',df.columns)
# All datatype in the Dataset
# print(df.dtypes)
# statistical summary
# print(df.describe())
# to check the null values in dataset
# print(df.isnull().sum())
# to check the duplicative values
# print(df.duplicated().sum())
# to remove duplicate data
# print(df.drop_duplicates())
sales = df['sales_amount'].to_numpy()
quantity = df['quantity'].to_numpy()
print("Total sales:", np.sum(sales))
print("Minimum sales:", np.min(sales))
print("Maximum sales:", np.max(sales))
print("Average sales:", np.mean(sales))
print("Median sales:", np.median(sales))
print("Total quantity:", np.sum(quantity))
print("Minimum quantity:", np.min(quantity))
print("Maximum quantity:", np.max(quantity))
print("Average quantity:", np.mean(quantity))
# Total revenual for each quantity
total_quantity = df.groupby('category')["sales_Amount"].sum()
print(total_quantity)
total_quantity = total_quantity.sort_values(ascending = False)
print(total_quantity)




