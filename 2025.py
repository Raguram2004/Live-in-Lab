import pandas as pd

# Use a raw string (prefix `r`) or escape backslashes `\\`
df = pd.read_csv(r"D:\College\project\heart_disease_100_samples.csv")

# Preview the dataset
print(df.head())
print(df.info())
