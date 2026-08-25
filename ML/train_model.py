import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load ECM dataset
data = pd.read_csv("ml/dataset.csv")

# Input features
X = data[
    [
        "RPM",
        "Temperature",
        "Engine_Load",
        "Throttle",
        "Speed",
        "Voltage",
        "Oxygen_Sensor"
    ]
]

# Target/output
y = data["Condition"]

# Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create the Machine Learning model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train the model
model.fit(X_train, y_train)

# Test the model
predictions = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, predictions)

print("AI MODEL TRAINED SUCCESSFULLY!")
print(f"Accuracy: {accuracy * 100:.2f}%")

print("\nClassification Report:")
print(classification_report(y_test, predictions))

# Save the trained model
joblib.dump(model, "ml/ecm_model.pkl")

print("\nModel saved as: ml/ecm_model.pkl")