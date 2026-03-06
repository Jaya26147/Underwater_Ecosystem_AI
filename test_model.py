import pickle
import numpy as np

# Load model
with open("model/ecosystem_model.pkl", "rb") as f:
    model = pickle.load(f)

# Sample input
# Format:
# Temperature, pH, Dissolved_Oxygen, Salinity, Pollution_Index, Coral_Cover

import pandas as pd

sample_data = pd.DataFrame([[32, 7.5, 3.0, 36, 85, 20]],
columns=[
"Temperature",
"pH",
"Dissolved_Oxygen",
"Salinity",
"Pollution_Index",
"Coral_Cover_Percentage"
])

prediction = model.predict(sample_data)

if prediction[0] == 1:
    print("⚠ Ecosystem At Risk of Collapse!")
else:
    print("✅ Ecosystem is Stable")