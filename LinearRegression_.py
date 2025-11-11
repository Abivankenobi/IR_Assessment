import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import numpy as np

# Load and clean data
df = pd.read_csv("Variables.csv")

# Convert string columns with commas to numeric
df['Race or ethnicity'] = df['Race or ethnicity'].replace(',', '', regex=True).astype(float)
df['Religion'] = df['Religion'].replace(',', '', regex=True).astype(float)

# Define independent (X) and dependent (y) variables
X = df[['Race or ethnicity', 'Religion', 'Language',
        'Immigrants / Newcomers to Canada', 'Other similar factors','Sexual orientation','Mental or Physical Disability','Sex and gender']]
y = df['Indian Exports']

# Fit multiple linear regression model
model = LinearRegression()
model.fit(X, y)

# Predictions and R²
y_pred = model.predict(X)
r2 = r2_score(y, y_pred)

# Correlation matrix
corr = df.corr(numeric_only=True)

# Display results
print("Regression Coefficients:")
for col, coef in zip(X.columns, model.coef_):
    print(f"{col}: {coef:.4f}")
print(f"\nIntercept: {model.intercept_:.4f}")
print(f"R² Score: {r2:.4f}\n")

print("Correlation Matrix:\n", corr)
