
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("dataset.csv")

print("=" * 60)
print("       ADVANCED DATA CLEANING WITH PANDAS")
print("=" * 60)

print("\nORIGINAL DATASET:")
print(df)

# 1. Display dataset information
print("\nDATASET INFORMATION:")
print(df.info())

# 2. Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# 3. Remove duplicate records
df.drop_duplicates(inplace=True)

# 4. Clean text columns
for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

# 5. Handle missing numerical values
for column in df.select_dtypes(include=np.number).columns:
    df[column] = df[column].fillna(df[column].median())

# 6. Handle missing categorical values
for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].fillna("Unknown")

# 7. Convert column names to lowercase
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# 8. Display cleaned dataset
print("\nCLEANED DATASET:")
print(df)

# 9. Check remaining missing values
print("\nREMAINING MISSING VALUES:")
print(df.isnull().sum())

# 10. Save cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED SUCCESSFULLY!")
print("Cleaned file: cleaned_dataset.csv")
print("=" * 60)
