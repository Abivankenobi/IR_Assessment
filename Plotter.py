import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load and clean data
df = pd.read_csv("Variables.csv")

# Convert string columns with commas to numeric
df['Race or ethnicity'] = df['Race or ethnicity'].replace(',', '', regex=True).astype(float)
df['Religion'] = df['Religion'].replace(',', '', regex=True).astype(float)

# Define independent (X) and dependent (y) variables
X = df[['Race or ethnicity', 'Religion', 'Language',
        'Other similar factors']]
y = df['Indian Exports']
x_columns = X.columns

# Get the name of the y Series
y_name = y.name

# Create a figure and a grid of subplots.
# We have 8 independent variables, so a 4x2 grid is suitable.
fig, axes = plt.subplots(nrows=4, ncols=2, figsize=(15, 20))

# Flatten the 4x2 grid of axes into a 1D array for easier iteration
axes = axes.flatten()

# Loop through each independent variable
for i, col in enumerate(x_columns):
    # Select the current subplot
    ax = axes[i]

    # Create a scatter plot of the independent variable vs. the dependent variable
    ax.scatter(X[col], y, alpha=0.5)

    # Set the title and labels
    ax.set_title(f'{y_name} vs. {col}', fontsize=12)
    ax.set_xlabel(col)
    ax.set_ylabel(y_name)

# Adjust layout to prevent titles and labels from overlapping
plt.tight_layout()

# Save the figure to a file
plot_filename = "exports_vs_variables_scatter.png"
plt.savefig(plot_filename)

print(f"Plot successfully saved to {plot_filename}")