
from flask import Flask, render_template, request, redirect, url_for
import joblib
import os
import sqlite3
from pathlib import Path
from datetime import datetime

app = Flask(__name__)

# --------------------------------
# 1. PROJECT PATH CONFIGURATION
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "model" / "spam_classifier.pkl"

DATABASE = os.environ.get(
    "DATABASE_PATH",
    str(BASE_DIR / "prediction_history.db")
)

# --------------------------------
# 2. LOAD MACHINE LEARNING MODEL
# --------------------------------

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Trained model not found at: {MODEL_PATH}. "
        "Please run train_model.py first."
    )

model = joblib.load(MODEL_PATH)

# --------------------------------
# 3. DATABASE CONNECTION
# --------------------------------

def get_db_connection():
    conn = sqlite3.connect(DATABASE, timeout=30)
    conn.row_factory = sqlite3.Row
    return conn


# --------------------------------
# 4. DATABASE INITIALIZATION
# --------------------------------

def init_db():

    db_directory = Path(DATABASE).parent
    db_directory.mkdir(parents=True, exist_ok=True)

    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message TEXT NOT NULL,
            result TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Initialize database when the application loads
init_db()


# --------------------------------
# 5. HOME PAGE AND EMAIL PREDICTION
# --------------------------------

@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    message = ""

    if request.method == "POST":

        message = request.form.get("message", "").strip()

        if message:

            prediction = model.predict([message])[0]

            if prediction == 1:
                result = "SPAM EMAIL"
            else:
                result = "HAM EMAIL"

            conn = get_db_connection()

            conn.execute("""
                INSERT INTO history (message, result, timestamp)
                VALUES (?, ?, ?)
            """, (
                message,
                result,
                datetime.now().strftime("%d-%m-%Y %I:%M %p")
            ))

            conn.commit()
            conn.close()

    # --------------------------------
    # 6. SEARCH PREDICTION HISTORY
    # --------------------------------

    search = request.args.get("search", "").strip()

    conn = get_db_connection()

    if search:

        history = conn.execute("""
            SELECT * FROM history
            WHERE message LIKE ?
            ORDER BY id DESC
            LIMIT 10
        """, ('%' + search + '%',)).fetchall()

    else:

        history = conn.execute("""
            SELECT * FROM history
            ORDER BY id DESC
            LIMIT 10
        """).fetchall()

    # --------------------------------
    # 7. DASHBOARD STATISTICS
    # --------------------------------

    total_emails = conn.execute(
        "SELECT COUNT(*) FROM history"
    ).fetchone()[0]

    spam_emails = conn.execute(
        "SELECT COUNT(*) FROM history WHERE result = ?",
        ("SPAM EMAIL",)
    ).fetchone()[0]

    ham_emails = conn.execute(
        "SELECT COUNT(*) FROM history WHERE result = ?",
        ("HAM EMAIL",)
    ).fetchone()[0]

    conn.close()

    # --------------------------------
    # 8. RENDER HTML PAGE
    # --------------------------------

    return render_template(
        "index.html",
        result=result,
        message=message,
        history=history,
        total_emails=total_emails,
        spam_emails=spam_emails,
        ham_emails=ham_emails,
        search=search
    )


# --------------------------------
# 9. DELETE INDIVIDUAL PREDICTION
# --------------------------------

@app.route("/delete/<int:id>", methods=["POST"])
def delete_prediction(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM history WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


# --------------------------------
# 10. CLEAR COMPLETE HISTORY
# --------------------------------

@app.route("/clear-history", methods=["POST"])
def clear_history():

    conn = get_db_connection()

    conn.execute("DELETE FROM history")

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


# --------------------------------
# 11. HEALTH CHECK
# --------------------------------

@app.route("/health")
def health():

    return {
        "status": "healthy",
        "application": "Fake Mail Detection System"
    }, 200


# --------------------------------
# 12. RUN APPLICATION
# --------------------------------

if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
