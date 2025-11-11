import pandas as pd
import matplotlib.pyplot as plt

# Load your data
df = pd.read_csv('Variables.csv')

# Print summary to understand columns
print(df.describe())
print(df.columns)

# Let's assume first column is x-axis and next five are y-values
x = df.iloc[:, 0]
y1 = df.iloc[:, 1]
y2 = df.iloc[:, 2]
y3 = df.iloc[:, 3]
y4 = df.iloc[:, 4]
y5 = df.iloc[:, 5]

plt.figure(figsize=(10,6))
plt.plot(x, y1, label=df.columns[1])
plt.plot(x, y2, label=df.columns[2])
plt.plot(x, y3, label=df.columns[3])
plt.plot(x, y4, label=df.columns[4])
plt.plot(x, y5, label=df.columns[5])

plt.xlabel(df.columns[0])
plt.ylabel("Values")
plt.title("Comparison of Four Columns vs " + df.columns[0])
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
