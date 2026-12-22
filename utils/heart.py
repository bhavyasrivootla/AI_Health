import numpy as np
import joblib

heart_model = joblib.load("models/heart_model.pkl")

def heart_predict(age, sex, bp, chol, smoke, diabetes, family, bmi):

    input_array = np.array([
        age, sex, bp, chol,
        smoke, diabetes, family, bmi
    ]).reshape(1, -1)

    prediction = heart_model.predict(input_array)[0]
    prediction = heart_model.predict(input_array)[0]
    probability = heart_model.predict_proba(input_array)[0][1] * 100

    if prediction == 1:
        return "Heart Disease Detected", probability, "HIGH"
    else:
        return "No Heart Disease", probability, "LOW"