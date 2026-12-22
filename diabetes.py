import gradio as gr
import numpy as np
import joblib

print("Loading diabetes model...")

# ✅ Load model
diabetes_model = joblib.load("models/diabetes_model.pkl")

print("✅ Model loaded")

# ================= PREDICT =================
def predict(preg, glucose, bp, skin, insulin, bmi, dpf, age):

    try:
        input_array = np.array([
            preg, glucose, bp, skin,
            insulin, bmi, dpf, age
        ]).reshape(1, -1)

        prediction = diabetes_model.predict(input_array)[0]
        probability = diabetes_model.predict_proba(input_array)[0][1] * 100

        if prediction == 1:
            result = "Diabetes Detected"
            risk = f"🔴 HIGH RISK ({probability:.2f}%)"
        else:
            result = "No Diabetes"
            risk = f"🟢 LOW RISK ({probability:.2f}%)"

        return result, f"{probability:.2f}%", risk

    except Exception as e:
        print("Error:", e)
        return "Error", "-", "-"


# ================= UI =================
with gr.Blocks() as app:

    gr.Markdown("# 🩺 Diabetes Detection (Test Mode)")

    with gr.Row():
        preg = gr.Number(label="Pregnancies")
        glucose = gr.Number(label="Glucose")
        bp = gr.Number(label="Blood Pressure")
        skin = gr.Number(label="Skin Thickness")

    with gr.Row():
        insulin = gr.Number(label="Insulin")
        bmi = gr.Number(label="BMI")
        dpf = gr.Number(label="Diabetes Pedigree Function")
        age = gr.Number(label="Age")

    btn = gr.Button("🔍 Analyze", variant="primary")

    result = gr.Textbox(label="Prediction")
    conf = gr.Textbox(label="Confidence")
    risk = gr.Textbox(label="Risk Indicator")

    btn.click(
        predict,
        inputs=[preg, glucose, bp, skin, insulin, bmi, dpf, age],
        outputs=[result, conf, risk]
    )

app.launch()