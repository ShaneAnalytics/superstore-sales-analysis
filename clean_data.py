import pandas as pd
df =pd.read_excel("sample_-_superstore.xls")
print("Original dataset")
print(df.head())

df_clean = df.copy()

df_clean = df_clean.drop_duplicates()
print("Cleaned dataset")
print(df_clean.head())

for col in df_clean.select_dtypes(include=['object']).columns:
    df_clean[col] = df_clean[col].str.strip()

df_clean["Order Date"] = pd.to_datetime(df_clean["Order Date"])
df_clean["Ship Date"] = pd.to_datetime(df_clean["Ship Date"])

for col in df_clean.select_dtypes(include=['number']).columns:
    df_clean[col] = df_clean[col].fillna(df_clean[col].median())

df_clean['Order Date'] = df_clean['Order Date'].fillna(df_clean['Order Date'].median())
df_clean['Ship Date'] = df_clean['Ship Date'].fillna(df_clean['Ship Date'].median())

df_clean = df_clean.dropna(subset=["Order ID"])

print("\nMissing Values:")
print(df_clean.isnull().sum())

print("\nDuplicates Remaining:")
print(df_clean.duplicated().sum())

print("\nNegative Profits:")
print((df_clean["Profit"] < 0).sum())

df_clean.to_csv("cleaned_superstore.csv", index=False)
print("\nCleaning Completed Successfully!")
print("Final Dataset Shape:", df_clean.shape)

print(df_clean[df_clean["Order ID"].isnull()])