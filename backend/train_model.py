import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
data = pd.read_csv('../dataset/machine_data.csv')

# Features and target
X = data[['temp', 'vibration', 'pressure']]
y = data['failure']

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# Save model
joblib.dump(model, 'model.pkl')

print("✅ Model trained and saved as model.pkl")