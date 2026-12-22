import numpy as np
import joblib

diabetes_model = joblib.load("models/diabetes_model.pkl")

def diabetes_predict(preg, glucose, bp, skin, insulin, bmi, dpf, age):

    input_array = np.array([
        preg, glucose, bp, skin,
        insulin, bmi, dpf, age
    ]).reshape(1, -1)

    prediction = diabetes_model.predict(input_array)[0]
    probability = diabetes_model.predict_proba(input_array)[0][1] * 100

    if prediction == 1:
        return "Diabetes Detected", probability, "HIGH"
    else:
        return "No Diabetes", probability, "LOW"