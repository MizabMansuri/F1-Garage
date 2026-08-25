import pandas as pd
import random

data = []

for i in range(5000):

    condition = random.choice([
        "Normal",
        "Overheating",
        "Misfire",
        "Sensor Abnormality",
        "Voltage Problem"
    ])

    if condition == "Normal":
        rpm = random.randint(800, 4000)
        temperature = random.randint(80, 100)
        engine_load = random.randint(20, 70)
        throttle = random.randint(10, 60)
        speed = random.randint(0, 120)
        voltage = round(random.uniform(13.5, 14.5), 2)
        oxygen = round(random.uniform(0.1, 0.9), 2)

    elif condition == "Overheating":
        rpm = random.randint(1500, 5000)
        temperature = random.randint(105, 125)
        engine_load = random.randint(60, 100)
        throttle = random.randint(40, 100)
        speed = random.randint(20, 150)
        voltage = round(random.uniform(12.5, 14.2), 2)
        oxygen = round(random.uniform(0.1, 0.9), 2)

    elif condition == "Misfire":
        rpm = random.randint(800, 4500)
        temperature = random.randint(80, 105)
        engine_load = random.randint(40, 95)
        throttle = random.randint(20, 90)
        speed = random.randint(0, 130)
        voltage = round(random.uniform(12.5, 14.2), 2)
        oxygen = round(random.uniform(0.8, 1.5), 2)

    elif condition == "Sensor Abnormality":
        rpm = random.randint(800, 4500)
        temperature = random.randint(70, 110)
        engine_load = random.randint(20, 90)
        throttle = random.randint(10, 100)
        speed = random.randint(0, 140)
        voltage = round(random.uniform(12.5, 14.5), 2)
        oxygen = round(random.uniform(1.2, 2.0), 2)

    else:
        rpm = random.randint(800, 4500)
        temperature = random.randint(75, 105)
        engine_load = random.randint(20, 90)
        throttle = random.randint(10, 90)
        speed = random.randint(0, 140)
        voltage = round(random.uniform(10.5, 12.2), 2)
        oxygen = round(random.uniform(0.1, 0.9), 2)

    data.append([
        rpm,
        temperature,
        engine_load,
        throttle,
        speed,
        voltage,
        oxygen,
        condition
    ])

columns = [
    "RPM",
    "Temperature",
    "Engine_Load",
    "Throttle",
    "Speed",
    "Voltage",
    "Oxygen_Sensor",
    "Condition"
]

df = pd.DataFrame(data, columns=columns)

df.to_csv("ml/dataset.csv", index=False)

print("ECM dataset created successfully!")
print("Total records:", len(df))
print("\nCondition distribution:")
print(df["Condition"].value_counts())