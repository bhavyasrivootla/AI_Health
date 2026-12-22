def get_insights(label):

    info = {

        # ================= BRAIN =================
        "Glioma": (
            ["Abnormal brain cell growth", "Tumor progression risk", "Pressure in brain", "Affects neural function", "May spread rapidly"],
            ["Seizures", "Memory loss", "Speech difficulty", "Headaches", "Vision problems"],
            ["Regular MRI scans", "Early diagnosis", "Follow treatment plan", "Avoid stress", "Medication adherence"],
            ["Healthy diet", "Mental relaxation", "Proper sleep", "Avoid alcohol", "Stay hydrated"],
            ["Consult neurosurgeon", "Neurologist follow-up", "Oncology support", "Regular checkups", "Emergency care if needed"]
        ),

        "Meningioma": (
            ["Tumor in brain lining", "Slow growth", "Pressure buildup", "Affects brain function", "Usually benign"],
            ["Vision issues", "Headaches", "Hearing loss", "Memory issues", "Seizures"],
            ["Routine MRI", "Early detection", "Follow medical advice", "Avoid stress", "Monitor symptoms"],
            ["Balanced diet", "Regular sleep", "Stress control", "Exercise", "Healthy routine"],
            ["Consult neurologist", "Neurosurgeon review", "Regular scans", "Specialist care", "Follow-ups"]
        ),

        "Pituitary": (
            ["Hormonal imbalance", "Affects endocrine system", "Tumor near gland", "Affects growth hormones", "Metabolism issues"],
            ["Vision loss", "Fatigue", "Weight changes", "Mood swings", "Hormone imbalance"],
            ["Hormone testing", "MRI scan", "Early diagnosis", "Follow medication", "Regular monitoring"],
            ["Healthy diet", "Exercise", "Stress management", "Sleep well", "Avoid junk food"],
            ["Consult endocrinologist", "Hormone specialist", "Neurologist", "Regular checkups", "Follow treatment"]
        ),

        "No Tumor": (
            ["Normal brain condition", "No abnormal growth", "Healthy neural function", "Stable condition", "No risk detected"],
            ["Minimal risk", "No major issues", "Normal functioning", "No symptoms", "Stable health"],
            ["Routine checkups", "Preventive screening", "Healthy habits", "Stay alert", "Annual MRI if needed"],
            ["Exercise regularly", "Balanced diet", "Sleep well", "Stay active", "Mental wellness"],
            ["General physician", "Routine consultation", "Preventive care", "Health monitoring", "No urgent action"]
        ),

        # ================= CHEST =================
        "COVID": (
            ["Viral lung infection", "Affects breathing", "Spreads easily", "Impacts oxygen levels", "Inflammation"],
            ["Breathing difficulty", "Fever", "Fatigue", "Lung damage", "Low oxygen"],
            ["Isolation", "Medication", "Mask usage", "Testing", "Medical supervision"],
            ["Rest", "Hydration", "Healthy food", "Avoid exertion", "Proper sleep"],
            ["Consult pulmonologist", "COVID specialist", "Emergency care if severe", "Follow-up check", "Home monitoring"]
        ),

        "Lung_Opacity": (
            ["Fluid in lungs", "Infection sign", "Reduced oxygen exchange", "Inflammation", "Lung abnormality"],
            ["Breathing issues", "Cough", "Chest pain", "Fatigue", "Low oxygen"],
            ["Early diagnosis", "Medication", "Avoid pollution", "Regular scans", "Doctor consultation"],
            ["Clean air", "Rest", "Healthy diet", "Hydration", "Avoid smoking"],
            ["Consult chest specialist", "Pulmonologist", "Regular follow-up", "Medical tests", "Treatment plan"]
        ),

        "Viral Pneumonia": (
            ["Lung inflammation", "Infection", "Fluid buildup", "Reduced oxygen", "Respiratory distress"],
            ["Severe breathing issues", "Fever", "Cough", "Chest pain", "Weakness"],
            ["Medical supervision", "Medication", "Hospital care if severe", "Early diagnosis", "Follow-up"],
            ["Hydration", "Rest", "Healthy diet", "Avoid cold exposure", "Sleep well"],
            ["Pulmonologist", "Chest specialist", "Emergency care", "Follow-ups", "Respiratory therapy"]
        ),

        "Normal": (
            ["Healthy lungs", "No infection", "Clear airways", "Normal oxygen flow", "Stable condition"],
            ["Low risk", "No symptoms", "Healthy breathing", "Normal function", "No complications"],
            ["Preventive care", "Avoid pollution", "Regular checkups", "Healthy habits", "Vaccination"],
            ["Exercise", "Clean environment", "Balanced diet", "Hydration", "Avoid smoking"],
            ["Routine checkup", "General physician", "Preventive consultation", "Annual screening", "Healthy monitoring"]
        ),

        # ================= HEART =================
        "Heart Disease Detected": (
            ["Reduced blood flow", "Artery blockage", "Heart strain", "Poor circulation", "Cardiac risk"],
            ["Heart attack", "Chest pain", "Shortness of breath", "Fatigue", "Irregular heartbeat"],
            ["Monitor BP", "Control cholesterol", "Medication", "Regular ECG", "Doctor visits"],
            ["Low-fat diet", "Exercise", "Avoid smoking", "Stress control", "Healthy weight"],
            ["Consult cardiologist", "Heart specialist", "Regular monitoring", "Emergency care", "Follow-up"]
        ),

        "No Heart Disease": (
            ["Healthy heart", "Normal blood flow", "Stable condition", "No blockage", "Low risk"],
            ["Minimal risk", "Normal functioning", "No symptoms", "Stable health", "Good circulation"],
            ["Routine check", "Healthy lifestyle", "Preventive care", "Regular exercise", "Balanced diet"],
            ["Exercise", "Healthy eating", "Sleep well", "Stay active", "Avoid stress"],
            ["General physician", "Routine checkup", "Preventive consultation", "Annual screening", "Healthy monitoring"]
        ),

        # ================= DIABETES =================
        "Diabetes Detected": (
            ["High blood sugar", "Insulin resistance", "Metabolic disorder", "Chronic condition", "Affects organs"],
            ["Kidney damage", "Nerve issues", "Vision loss", "Heart risk", "Slow healing"],
            ["Control sugar", "Regular monitoring", "Medication", "Diet control", "Doctor visits"],
            ["Exercise", "Healthy diet", "Avoid sugar", "Weight control", "Hydration"],
            ["Consult endocrinologist", "Diabetes specialist", "Regular checkups", "Monitoring", "Treatment plan"]
        ),

        "No Diabetes": (
            ["Normal glucose", "Stable metabolism", "Healthy condition", "Low risk", "No disorder"],
            ["Minimal risk", "No symptoms", "Stable health", "Good metabolism", "Normal sugar"],
            ["Balanced diet", "Regular exercise", "Routine check", "Preventive care", "Healthy habits"],
            ["Stay active", "Healthy eating", "Sleep well", "Hydration", "Avoid junk food"],
            ["General physician", "Routine checkup", "Preventive care", "Monitoring", "Healthy lifestyle"]
        )
    }

    return info.get(label, (
        ["Unknown condition"]*5,
        ["Consult doctor"]*5,
        ["Medical checkup required"]*5,
        ["Maintain healthy lifestyle"]*5,
        ["Specialist consultation"]*5
    ))