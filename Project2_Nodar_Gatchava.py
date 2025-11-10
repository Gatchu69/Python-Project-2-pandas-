import pandas as pd
import numpy as np

print("Import Successful")

#Task 1 Data Loading & Exploration
customers = pd.read_csv('customers.csv')
products = pd.read_csv('products.csv')
transactions = pd.read_csv('transactions.csv')

print (" Data loaded successfully !")

for name, df in [('Customers', customers), ('Products', products), ('Transactions', transactions)]:
    print(f"\n{name} Info:")
    print(df.info())
    print(df.head())



print(len(customers)) # Customers

print(customers['country'].value_counts()) # Customers by country

print(customers['age'].min(), customers['age'].max()) # age

print(customers['email'].isnull().sum()) # missing emails

print(customers.duplicated().sum()) # duplicates


# Explore Products
print(products.shape[0]) # total

print(products['category'].unique()) # categories

print(products['category'].value_counts()) # count

print(products['price'].min(), products['price'].max()) # price range

print(products[products['stock'] == 0]) # stock

print(products.isnull().sum()) # quality check

# Transactions
print(len(transactions)) # total

print(transactions['payment_method'].value_counts())

print(transactions['transaction_date'].min(), transactions['transaction_date'].max())

print(transactions['quantity'].isnull().sum())

print(transactions['transaction_id'].duplicated().sum())

# TASK 2
# Missing emails
missing_emails = customers['email'].isnull().sum()
customers = customers.dropna(subset=['email'])
print("Removed customers with missing emails:", missing_emails)

#Remove duplicates
duplicates = customers.duplicated().sum()
customers = customers.drop_duplicates()
print("Removed duplicates:", duplicates)

#Standardize country names
customers['country'] = customers['country'].replace(['USA', 'US'], 'United States')

#Verify
print(customers.isnull().sum())
print(customers.duplicated().sum())
print("Final customer count:", len(customers))


# fill
products['price'] = products.groupby('category')['price'].transform(
    lambda x: x.fillna(x.median())
)

products['price'] = products['price'].abs()

products['product_name'] = products['product_name'].str.strip()

print(products['price'].isnull().sum())
print(products[products['price'] < 0])

filled_qty = transactions['quantity'].isnull().sum()
transactions['quantity'] = transactions['quantity'].fillna(1)
print("Filled missing quantity:", filled_qty)

duplicates_tx = transactions['transaction_id'].duplicated().sum()
transactions = transactions.drop_duplicates(subset='transaction_id')
print("Removed duplicates:", duplicates_tx)

summary = pd.DataFrame({
    'Dataset': ['Customers', 'Products', 'Transactions'],
    'Final Rows': [len(customers), len(products), len(transactions)]
})
print(summary)

# Task 3
merged = pd.merge(transactions, customers, on='customer_id')
merged = pd.merge(merged, products, on='product_id')

print("Merged data shape:", merged.shape)
merged.head()



