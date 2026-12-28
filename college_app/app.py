
import sqlite3
import re

from flask import (
    Flask, render_template, request,
    redirect, url_for, flash
)

app = Flask(__name__)
app.secret_key = "kle_college_secret_key"

DB_NAME = "kle_admissions.db"


# DATABASE CONNECTION
def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


# CREATE DATABASE TABLE
def init_db():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            course TEXT NOT NULL,
            percentage REAL NOT NULL,
            status TEXT NOT NULL DEFAULT 'Pending'
        )
    """)

    conn.commit()
    conn.close()


# HOME PAGE AND SEARCH
@app.route("/")
def index():

    search = request.args.get("search", "").strip()

    conn = get_db_connection()

    applications = conn.execute("""
        SELECT * FROM applications
        WHERE student_name LIKE ?
        OR email LIKE ?
        ORDER BY id DESC
    """, (f"%{search}%", f"%{search}%")).fetchall()

    total = conn.execute(
        "SELECT COUNT(*) FROM applications"
    ).fetchone()[0]

    pending = conn.execute(
        "SELECT COUNT(*) FROM applications WHERE status='Pending'"
    ).fetchone()[0]

    approved = conn.execute(
        "SELECT COUNT(*) FROM applications WHERE status='Approved'"
    ).fetchone()[0]

    rejected = conn.execute(
        "SELECT COUNT(*) FROM applications WHERE status='Rejected'"
    ).fetchone()[0]

    conn.close()

    return render_template(
        "index.html",
        applications=applications,
        total=total,
        pending=pending,
        approved=approved,
        rejected=rejected,
        search=search
    )


# CREATE APPLICATION
@app.route("/create", methods=["POST"])
def create_application():

    student_name = request.form.get("student_name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    course = request.form.get("course", "").strip()

    try:
        percentage = float(request.form.get("percentage", ""))
    except ValueError:
        flash("Please enter a valid percentage.")
        return redirect(url_for("index"))

    if not all([student_name, email, phone, course]):
        flash("All fields are required.")
        return redirect(url_for("index"))

    if not re.fullmatch(r"[6-9]\d{9}", phone):
        flash("Enter a valid 10-digit mobile number.")
        return redirect(url_for("index"))

    if not 0 <= percentage <= 100:
        flash("Percentage must be between 0 and 100.")
        return redirect(url_for("index"))

    conn = get_db_connection()

    conn.execute("""
        INSERT INTO applications
        (student_name, email, phone, course, percentage, status)
        VALUES (?, ?, ?, ?, ?, 'Pending')
    """, (student_name, email, phone, course, percentage))

    conn.commit()
    conn.close()

    flash("Application submitted successfully!")

    return redirect(url_for("index"))


# UPDATE APPLICATION
@app.route("/update/<int:id>", methods=["POST"])
def update_application(id):

    student_name = request.form.get("student_name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    course = request.form.get("course", "").strip()
    status = request.form.get("status", "")

    try:
        percentage = float(request.form.get("percentage", ""))
    except ValueError:
        flash("Invalid percentage.")
        return redirect(url_for("index"))

    if not all([student_name, email, phone, course]):
        flash("All fields are required.")
        return redirect(url_for("index"))

    if not re.fullmatch(r"[6-9]\d{9}", phone):
        flash("Enter a valid 10-digit mobile number.")
        return redirect(url_for("index"))

    if not 0 <= percentage <= 100:
        flash("Percentage must be between 0 and 100.")
        return redirect(url_for("index"))

    if status not in ["Pending", "Approved", "Rejected"]:
        flash("Invalid admission status.")
        return redirect(url_for("index"))

    conn = get_db_connection()

    conn.execute("""
        UPDATE applications
        SET student_name=?,
            email=?,
            phone=?,
            course=?,
            percentage=?,
            status=?
        WHERE id=?
    """, (
        student_name,
        email,
        phone,
        course,
        percentage,
        status,
        id
    ))

    conn.commit()
    conn.close()

    flash("Application updated successfully!")

    return redirect(url_for("index"))


# DELETE APPLICATION
@app.route("/delete/<int:id>", methods=["POST"])
def delete_application(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM applications WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    flash("Application deleted successfully!")

    return redirect(url_for("index"))


# RUN APPLICATION
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
