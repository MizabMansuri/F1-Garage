from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load("ml/ecm_model.pkl")


@app.route("/", methods=["GET", "POST"])
def dashboard():

    result = None

    if request.method == "POST":

        rpm = float(request.form["rpm"])
        temperature = float(request.form["temperature"])
        engine_load = float(request.form["engine_load"])
        throttle = float(request.form["throttle"])
        speed = float(request.form["speed"])
        voltage = float(request.form["voltage"])
        oxygen = float(request.form["oxygen"])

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

        prediction = model.predict(data)[0]
        confidence = model.predict_proba(data).max() * 100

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
            recommendation = "Inspect vehicle sensors and wiring."

        elif prediction == "Voltage Problem":
            severity = "HIGH"
            health = 55
            recommendation = "Check the battery, alternator and electrical system."

        else:
            severity = "LOW"
            health = 95
            recommendation = "No major problem detected. Continue regular maintenance."

        result = {
            "prediction": prediction,
            "confidence": round(confidence, 2),
            "severity": severity,
            "health": health,
            "recommendation": recommendation
        }

    return render_template("dashboard.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)