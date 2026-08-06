from ml.prepare_data import DataPreparation


processor = DataPreparation()




df = processor.run("AAPL")


print(df.head())

print("\nColumns:")
print(df.columns)

print("\nShape:")
print(df.shape)

print("\nMissing values:")
print(df.isnull().sum())

