import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Load dataset
data = pd.read_csv("data/ocean_data.csv")

# Features and Target
X = data.drop("Collapse_Status", axis=1)
y = data["Collapse_Status"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Accuracy
accuracy = model.score(X_test, y_test)

print("Model Accuracy:", accuracy)
import pickle

# Save model
with open("model/ecosystem_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully!")