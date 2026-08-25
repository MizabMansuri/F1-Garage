import random
import time


def generate_data(mode="Normal"):

    if mode == "Normal":
        rpm = random.randint(800, 4000)
        temperature = random.randint(80, 100)
        engine_load = random.randint(20, 70)
        throttle = random.randint(10, 60)
        speed = random.randint(0, 120)
        voltage = round(random.uniform(13.5, 14.5), 2)
        oxygen = round(random.uniform(0.1, 0.9), 2)

    elif mode == "Overheating":
        rpm = random.randint(1500, 5000)
        temperature = random.randint(105, 125)
        engine_load = random.randint(60, 100)
        throttle = random.randint(40, 100)
        speed = random.randint(20, 150)
        voltage = round(random.uniform(12.5, 14.2), 2)
        oxygen = round(random.uniform(0.1, 0.9), 2)

    elif mode == "Misfire":
        rpm = random.randint(800, 4500)
        temperature = random.randint(80, 105)
        engine_load = random.randint(40, 95)
        throttle = random.randint(20, 90)
        speed = random.randint(0, 130)
        voltage = round(random.uniform(12.5, 14.2), 2)
        oxygen = round(random.uniform(0.8, 1.5), 2)

    elif mode == "Sensor Abnormality":
        rpm = random.randint(800, 4500)
        temperature = random.randint(70, 110)
        engine_load = random.randint(20, 90)
        throttle = random.randint(10, 100)
        speed = random.randint(0, 140)
        voltage = round(random.uniform(12.5, 14.5), 2)
        oxygen = round(random.uniform(1.2, 2.0), 2)

    elif mode == "Voltage Problem":
        rpm = random.randint(800, 4500)
        temperature = random.randint(75, 105)
        engine_load = random.randint(20, 90)
        throttle = random.randint(10, 90)
        speed = random.randint(0, 140)
        voltage = round(random.uniform(10.5, 12.2), 2)
        oxygen = round(random.uniform(0.1, 0.9), 2)

    return {
        "RPM": rpm,
        "Temperature": temperature,
        "Engine_Load": engine_load,
        "Throttle": throttle,
        "Speed": speed,
        "Voltage": voltage,
        "Oxygen_Sensor": oxygen
    }


# Test the simulator
if __name__ == "__main__":

    print("F1 GARAGE - VIRTUAL ECM SIMULATOR")
    print("-----------------------------------")

    mode = input(
        "Enter mode (Normal / Overheating / Misfire / "
        "Sensor Abnormality / Voltage Problem): "
    )

    print("\nGenerating vehicle data...\n")

    for i in range(10):

        data = generate_data(mode)

        print(
            f"RPM: {data['RPM']} | "
            f"Temp: {data['Temperature']}°C | "
            f"Load: {data['Engine_Load']}% | "
            f"Throttle: {data['Throttle']}% | "
            f"Speed: {data['Speed']} km/h | "
            f"Voltage: {data['Voltage']}V | "
            f"Oxygen: {data['Oxygen_Sensor']}V"
        )

        time.sleep(1)