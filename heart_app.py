import gradio as gr
import numpy as np
import joblib

print("Loading heart model...")

# ✅ Load model directly
heart_model = joblib.load("models/heart_model.pkl")

print("✅ Model loaded")

# ================= PREDICT =================
def predict(age, sex, bp, chol, smoke, diabetes, family, bmi):

    try:
        input_array = np.array([
            age, sex, bp, chol,
            smoke, diabetes, family, bmi
        ]).reshape(1, -1)

        prediction = heart_model.predict(input_array)[0]
        probability = heart_model.predict_proba(input_array)[0][1] * 100

        if prediction == 1:
            result = "Heart Disease Detected"
            risk = f"🔴 HIGH RISK ({probability:.2f}%)"
        else:
            result = "No Heart Disease"
            risk = f"🟢 LOW RISK ({probability:.2f}%)"

        return result, f"{probability:.2f}%", risk

    except Exception as e:
        print("Error:", e)
        return "Error", "-", "-"


# ================= UI =================
with gr.Blocks() as app:

    gr.Markdown("# ❤️ Heart Disease Detection (Test Mode)")

    with gr.Row():
        age = gr.Number(label="Age")
        sex = gr.Radio([("Male",1),("Female",0)], label="Sex")
        bp = gr.Number(label="Blood Pressure")
        chol = gr.Number(label="Cholesterol")

    with gr.Row():
        smoke = gr.Radio([("Yes",1),("No",0)], label="Smoking")
        diabetes = gr.Radio([("Yes",1),("No",0)], label="Diabetes History")
        family = gr.Radio([("Yes",1),("No",0)], label="Family History")
        bmi = gr.Number(label="BMI")

    btn = gr.Button("🔍 Analyze", variant="primary")

    result = gr.Textbox(label="Prediction")
    conf = gr.Textbox(label="Confidence")
    risk = gr.Textbox(label="Risk")

    btn.click(
        predict,
        inputs=[age, sex, bp, chol, smoke, diabetes, family, bmi],
        outputs=[result, conf, risk]
    )

app.launch()