import pandas as pd

df = pd.read_csv('Dataset_Food_Behave/food_ordering_behavior_dataset.csv')

# Display the first few rows of the DataFrame
print(df.shape)
print(df.info())
print(df.describe())
