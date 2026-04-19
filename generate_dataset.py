import pandas as pd
import numpy as np
from sklearn.datasets import make_classification

np.random.seed(42)

X, y = make_classification(
    n_samples=1500,
    n_features=10,
    n_informative=7,
    n_redundant=2,
    n_classes=2,
    random_state=42
)

columns = [
    'age', 'blood_pressure', 'cholesterol', 'blood_sugar',
    'heart_rate', 'ecg_result', 'exercise_angina',
    'st_depression', 'num_vessels', 'thal_type'
]

df = pd.DataFrame(X, columns=columns)
df['diagnosis'] = y

# Round to 2 decimal places for readability
for col in columns:
    df[col] = df[col].round(2)

# Split into 3 user datasets
df[:500].to_csv('user1_heart_data.csv', index=False)
df[500:1000].to_csv('user2_heart_data.csv', index=False)
df[1000:].to_csv('user3_heart_data.csv', index=False)

print("✅ Created: user1_heart_data.csv (500 records)")
print("✅ Created: user2_heart_data.csv (500 records)")
print("✅ Created: user3_heart_data.csv (500 records)")
print("\nColumns:", list(df.columns))
print("Target column: diagnosis  (0 = No disease, 1 = Disease)")