import pandas as pd
import joblib

# Load trained AI model
model = joblib.load("ml/ecm_model.pkl")

print("\n================================")
print("       F1 GARAGE")
print("     ECM AI DIAGNOSIS")
print("================================\n")

# Get vehicle data
rpm = float(input("RPM: "))
temperature = float(input("Temperature (°C): "))
engine_load = float(input("Engine Load (%): "))
throttle = float(input("Throttle (%): "))
speed = float(input("Speed (km/h): "))
voltage = float(input("Voltage (V): "))
oxygen = float(input("Oxygen Sensor: "))

# Create input data
data = pd.DataFrame([[
    rpm,
    temperature,
    engine_load,
    throttle,
    speed,
    voltage,
    oxygen
]], columns=[
    "RPM",
    "Temperature",
    "Engine_Load",
    "Throttle",
    "Speed",
    "Voltage",
    "Oxygen_Sensor"
])

# AI prediction
prediction = model.predict(data)[0]
confidence = model.predict_proba(data).max() * 100

# Default values
severity = "LOW"
health = 90
recommendation = "Vehicle condition looks normal."

# Diagnosis rules
if prediction == "Overheating":
    severity = "HIGH"
    health = 45
    recommendation = "Inspect the cooling system immediately."

elif prediction == "Misfire":
    severity = "HIGH"
    health = 50
    recommendation = "Inspect spark plugs, ignition coils and fuel system."

elif prediction == "Sensor Abnormality":
    severity = "MEDIUM"
    health = 65
    recommendation = "Inspect the vehicle sensors and wiring."

elif prediction == "Voltage Problem":
    severity = "HIGH"
    health = 55
    recommendation = "Check the battery, alternator and electrical system."

elif prediction == "Normal":
    severity = "LOW"
    health = 95
    recommendation = "No major problem detected. Continue regular maintenance."

# Display result
print("\n================================")
print("          AI DIAGNOSIS")
print("================================")

print("Possible Problem :", prediction)
print(f"Confidence       : {confidence:.2f}%")
print("Severity         :", severity)
print("Vehicle Health   :", f"{health}/100")

print("\nRecommendation:")
print(recommendation)

print("\n================================")