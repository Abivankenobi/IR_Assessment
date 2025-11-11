import pandas as pd
import matplotlib.pyplot as plt

# Load your data
df = pd.read_excel('Canadian_Imports_USD_vs_SearchVolume.xlsx')

"""
# Drop missing values if any
df = df.dropna(subset=['IndianExports', 'Hate Sentiment'])

# Reshape your variables for sklearn
X = df[['Hate Sentiment']]   # Independent variable (2D)
y = df['IndianExports']    # Dependent variable (1D)

# Create and train the model
model = LinearRegression()
model.fit(X, y)

# Predict exports from search values
y_pred = model.predict(X)

# Print model stats
print(f"Intercept: {model.intercept_}")
print(f"Coefficient: {model.coef_[0]}")
print(f"R² Score: {model.score(X, y)}")

# Plot actual vs predicted
plt.figure(figsize=(10, 6))
plt.scatter(X, y, color='blue', label='Actual data')
plt.plot(X, y_pred, color='red', linewidth=2, label='Regression line')
plt.title('Linear Regression:Indian Exports vs SearchTerm:"India Hate"')
plt.xlabel('Public Sentiment Interest Index(Google Trends)')
plt.ylabel('Exports (USD)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
