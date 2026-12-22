
from flask import Flask, render_template, request, redirect, url_for
import joblib
import os
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Load machine learning model
model_path = os.path.join("model", "spam_classifier.pkl")
model = joblib.load(model_path)

DATABASE = "prediction_history.db"


# Database initialization
def init_db():
    conn = sqlite3.connect(DATABASE)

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


# Home page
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

            conn = sqlite3.connect(DATABASE)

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

    # Fetch history and statistics
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row

    search = request.args.get("search", "").strip()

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

    total_emails = conn.execute(
        "SELECT COUNT(*) FROM history"
    ).fetchone()[0]

    spam_emails = conn.execute(
        "SELECT COUNT(*) FROM history WHERE result = 'SPAM EMAIL'"
    ).fetchone()[0]

    ham_emails = conn.execute(
        "SELECT COUNT(*) FROM history WHERE result = 'HAM EMAIL'"
    ).fetchone()[0]

    conn.close()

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


# Delete individual prediction
@app.route("/delete/<int:id>", methods=["POST"])
def delete_prediction(id):

    conn = sqlite3.connect(DATABASE)

    conn.execute(
        "DELETE FROM history WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


# Clear complete prediction history
@app.route("/clear-history", methods=["POST"])
def clear_history():

    conn = sqlite3.connect(DATABASE)

    conn.execute("DELETE FROM history")

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


if __name__ == "__main__":

    init_db()

    app.run(debug=True)
