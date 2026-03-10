import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("penguins.csv")


print("First 5 rows:")
print(data.head())


print("\nAny null values present?")
print(data.isnull().values.any())


print("\nTotal null values in each column:")
print(data.isnull().sum())


plt.figure()
sns.heatmap(data.isnull(), cbar=False)
plt.title("Null Values Visualization")
plt.show()


categorical_cols = data.select_dtypes(include='object').columns
for col in categorical_cols:
    data[col].fillna(data[col].mode()[0], inplace=True)


numeric_cols = data.select_dtypes(include=['float64','int64']).columns
for col in numeric_cols:
    data[col].fillna(data[col].mean(), inplace=True)

print("\nNull values after handling:")
print(data.isnull().sum())

data.to_csv("penguins_cleaned.csv", index=False)
