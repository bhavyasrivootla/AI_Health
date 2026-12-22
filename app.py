from flask import Flask, request, render_template, redirect, session
import os
import time

from database import init_db, get_db_connection
from utils.brain import brain_predict
from utils.chest import chest_predict
from utils.heart import heart_predict
from utils.diabetes import diabetes_predict
from utils.insights import get_insights

app = Flask(__name__)
app.secret_key = "super_secret_key_123"   # stable key

app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

init_db()


def to_float(value, default=0.0):
    if value is None or str(value).strip() == "":
        return default
    return float(value)


def to_int(value, default=0):
    if value is None or str(value).strip() == "":
        return default
    return int(float(value))


# ================= LANDING =================
@app.route("/")
def landing():
    return render_template("landing.html")


# ================= LOGIN =================
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db_connection()
        try:
            cur = conn.cursor()
            cur.execute(
                "SELECT * FROM users WHERE username=? AND password=?",
                (username, password)
            )
            user = cur.fetchone()
        finally:
            conn.close()

        if user:
            session.clear()  # ✅ reset old session

            session["user"] = username
            session["role"] = user[3]
            session["user_id"] = user[0]

            session.permanent = True  # ✅ ensure session persists

            if user[3] == "admin":
                return redirect("/admin")
            elif user[3] == "doctor":
                return redirect("/doctor")
            else:
                return redirect("/patient")

    return render_template("login.html")


# ================= SIGNUP =================
@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db_connection()
        try:
            cur = conn.cursor()
            cur.execute("""
            INSERT INTO users (username, password, role)
            VALUES (?, ?, ?)
            """, (username, password, "patient"))
            conn.commit()
        finally:
            conn.close()

        return redirect("/login")

    return render_template("signup.html")


# ================= ADMIN =================
@app.route("/admin", methods=["GET", "POST"])
def admin():

    if session.get("role") != "admin":
        return redirect("/login")

    conn = get_db_connection()
    try:
        cur = conn.cursor()

        if request.method == "POST":
            username = request.form["username"]
            password = request.form["password"]
            specialization = request.form.get("specialization")

            cur.execute("""
            INSERT INTO users (username, password, role, specialization)
            VALUES (?, ?, ?, ?)
            """, (username, password, "doctor", specialization))
            conn.commit()

        cur.execute("SELECT username, specialization FROM users WHERE role='doctor'")
        doctors = cur.fetchall()
    finally:
        conn.close()

    return render_template("admin.html", doctors=doctors)


@app.route("/delete_doctor", methods=["POST"])
def delete_doctor():

    if session.get("role") != "admin":
        return redirect("/login")

    username = request.form["username"]

    conn = get_db_connection()
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM users WHERE username=? AND role='doctor'", (username,))
        conn.commit()
    finally:
        conn.close()

    return redirect("/admin")


# ================= PATIENT =================
@app.route("/patient", methods=["GET", "POST"])
def patient():

    if session.get("role") != "patient" or "user_id" not in session:
        return redirect("/login")

    if request.method == "POST":

        name = request.form.get("name")
        age = request.form.get("age")
        category = request.form.get("category")

        label = confidence = risk = None
        gradcam = segmentation = None
        infection = severity = None
        path = None

        # ================= IMAGE =================
        if category in ["brain", "chest"]:

            file = request.files.get("file")

            if not file or not file.filename:
                return "Please upload image"

            filename = f"{time.time()}_{file.filename}"
            path = os.path.join(UPLOAD_FOLDER, filename)
            file.save(path)

            if category == "brain":
                label, confidence, gradcam = brain_predict(path)
            else:
                label, confidence, infection, severity, gradcam, segmentation = chest_predict(path)

        # ================= HEART =================
        elif category == "heart":
            age_val = request.form.get("age_diabetes") or request.form.get("age")

            label, confidence, risk = heart_predict(
                to_float(age_val),
                to_int(request.form.get("sex"), 0),
                to_float(request.form.get("bp")),
                to_float(request.form.get("chol")),
                to_int(request.form.get("smoke"), 0),
                to_int(request.form.get("diabetes"), 0),
                to_int(request.form.get("family"), 0),
                to_float(request.form.get("bmi"))
            )

        # ================= DIABETES =================
        elif category == "diabetes":
            age_val = request.form.get("age") or request.form.get("age_diabetes")

            label, confidence, risk = diabetes_predict(
                to_float(request.form.get("preg")),
                to_float(request.form.get("glucose")),
                to_float(request.form.get("bp")),
                to_float(request.form.get("skin")),
                to_float(request.form.get("insulin")),
                to_float(request.form.get("bmi")),
                to_float(request.form.get("dpf")),
                to_float(age_val)
            )

        # ================= SAVE TO DB =================
        user_id = session.get("user_id")

        conn = get_db_connection()
        try:
            cur = conn.cursor()

            cur.execute("""
            INSERT INTO patients (user_id, name, age)
            VALUES (?, ?, ?)
            """, (user_id, name, age))
            patient_id = cur.lastrowid

            cur.execute("""
            SELECT id FROM users
            WHERE role='doctor' AND specialization=?
            ORDER BY RANDOM() LIMIT 1
            """, (category,))
            doc = cur.fetchone()

            if doc:
                doctor_id = doc[0]
            else:
                cur.execute("""
                SELECT id FROM users
                WHERE role='doctor'
                ORDER BY RANDOM() LIMIT 1
                """)
                fallback = cur.fetchone()
                doctor_id = fallback[0] if fallback else None

            print("Assigned Doctor ID:", doctor_id)  # ✅ DEBUG

            cur.execute("""
            INSERT INTO reports
            (patient_id, category, disease, confidence, severity,
            image_path, gradcam_path, segmentation_path, infection, risk,
            doctor_id, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                patient_id,
                category,
                label,
                confidence,
                severity,
                path,
                gradcam,
                segmentation,
                infection,
                risk,
                doctor_id,
                "New"
            ))

            report_id = cur.lastrowid
            conn.commit()

            cur.execute("SELECT advice FROM doctor_notes WHERE report_id=?", (report_id,))
            note = cur.fetchone()
            doctor_advice = note[0] if note else "Pending Doctor Review"
        finally:
            conn.close()

        effects, comp, prec, life, cons = get_insights(label)

        return render_template(
            "patient.html",
            prediction=label,
            confidence=round(confidence, 2),
            risk=risk,
            infection=infection,
            severity=severity,
            gradcam=gradcam,
            segmentation=segmentation,
            effects=effects,
            complications=comp,
            precautions=prec,
            lifestyle=life,
            consultation=[doctor_advice]
        )

    return render_template("patient.html")


# ================= HISTORY =================
@app.route("/history")
def history():

    if session.get("role") != "patient" or "user_id" not in session:
        return redirect("/login")

    conn = get_db_connection()
    try:
        cur = conn.cursor()
        cur.execute("""
        SELECT r.id, r.disease, r.confidence, r.timestamp
        FROM reports r
        JOIN patients p ON r.patient_id = p.id
        WHERE p.user_id = ?
        ORDER BY r.id DESC
        """, (session["user_id"],))
        reports = cur.fetchall()
    finally:
        conn.close()

    return render_template("history.html", reports=reports)


# ================= REPORT =================
@app.route("/report/<int:report_id>")
def report(report_id):

    conn = get_db_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT * FROM reports WHERE id=?", (report_id,))
        r = cur.fetchone()

        cur.execute("SELECT advice FROM doctor_notes WHERE report_id=?", (report_id,))
        doc = cur.fetchone()
    finally:
        conn.close()

    doctor_advice = doc[0] if doc else "Pending Doctor Review"

    effects, comp, prec, life, cons = get_insights(r[3])

    return render_template(
        "report.html",
        prediction=r[3],
        confidence=r[4],
        severity=r[5],
        infection=r[6],
        gradcam=r[9],
        segmentation=r[10],
        consultation=doctor_advice,
        effects=effects,
        complications=comp,
        precautions=prec,
        lifestyle=life
    )


# ================= DOCTOR =================
@app.route("/doctor")
def doctor():

    if session.get("role") != "doctor":
        return redirect("/login")

    conn = get_db_connection()
    try:
        cur = conn.cursor()
        cur.execute("""
        SELECT reports.id, patients.name, reports.category,
               reports.disease, reports.confidence,
               reports.severity, reports.status
        FROM reports
        JOIN patients ON reports.patient_id = patients.id
        WHERE reports.doctor_id = ?
        ORDER BY reports.id DESC
        """, (session["user_id"],))
        data = cur.fetchall()
    finally:
        conn.close()

    return render_template("doctor.html", reports=data)


# ================= ADD ADVICE =================
@app.route("/add_advice", methods=["POST"])
def add_advice():

    report_id = request.form["report_id"]
    advice = request.form["advice"]

    conn = get_db_connection()
    try:
        cur = conn.cursor()
        cur.execute("""
        INSERT INTO doctor_notes (report_id, doctor_id, advice)
        VALUES (?, ?, ?)
        """, (report_id, session.get("user_id"), advice))

        cur.execute("""
        UPDATE reports SET status='Reviewed'
        WHERE id=?
        """, (report_id,))

        conn.commit()
    finally:
        conn.close()

    return redirect("/doctor")


# ================= LOGOUT =================
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)