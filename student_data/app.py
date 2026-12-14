"""
Student Data - Pertemuan 14: Implementing Databases in Web Applications
with Flask and SQLite (slides 5-13).

CRUD map (slide 8):
    Read    GET  /                SELECT * FROM students ORDER BY name
    Create  POST /add             INSERT INTO students(...) VALUES(?,?,?,?)
    Update  POST /edit/<int:id>   UPDATE students SET ... WHERE id=?
    Delete  POST /delete/<int:id> DELETE FROM students WHERE id=?

Lab exercises implemented:
    Lab 02 - cohort INTEGER column, shown on the home page
    Lab 03 - name search with WHERE name LIKE ? (parameterized)
    Lab 04 - flash() success message after add, edit and delete

Project structure (slide 5):
    student_data/
    ├── app.py
    ├── schema.sql
    ├── templates/
    │   ├── base.html
    │   ├── index.html
    │   └── form.html
    ├── static/style.css
    └── instance/
        └── campus.db        (created by init_db())

Run:
    pip install flask
    python init_db.py                    (or: flask --app app shell -> init_db())
    python app.py
Then open http://127.0.0.1:5000

Safety: every value coming from request.form / request.args is passed with the
? placeholder - never build SQL with f-strings, + or .format() (slide 11).
"""

import os
import sqlite3

from flask import (Flask, flash, g, redirect, render_template,
                   request, url_for)

app = Flask(__name__)
app.secret_key = "ganti-dengan-kunci-rahasia"   # needed by flash()

DATABASE = os.path.join(app.instance_path, "campus.db")


# --- One connection per request, closed when the request ends (slide 7) -----
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row      # row["name"] instead of row[2]
    return g.db


@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()


# --- Create the table once from schema.sql (slide 6) ------------------------
def init_db():
    os.makedirs(app.instance_path, exist_ok=True)
    db = get_db()
    with app.open_resource("schema.sql") as f:
        db.executescript(f.read().decode("utf8"))
    db.commit()


# --- READ: list all students, optional ?q= name search (Lab 03) -------------
@app.route("/")
def index():
    q = request.args.get("q", "").strip()
    db = get_db()
    if q:
        # Parameterized: the value is sent separately from the SQL statement,
        # so an input such as  ' OR '1'='1  is searched as plain text.
        rows = db.execute(
            "SELECT * FROM students WHERE name LIKE ? ORDER BY name",
            (f"%{q}%",),
        ).fetchall()
    else:
        rows = db.execute("SELECT * FROM students ORDER BY name").fetchall()
    return render_template("index.html", data=rows, q=q)


# --- CREATE: form + INSERT (slide 9, Lab 04 flash) --------------------------
@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        f = request.form
        db = get_db()
        try:
            db.execute(
                "INSERT INTO students (student_no, name, major, cohort) "
                "VALUES (?, ?, ?, ?)",
                (f["student_no"].strip(), f["name"].strip(),
                 f["major"].strip(), int(f["cohort"])),
            )
            db.commit()
        except sqlite3.IntegrityError:
            # UNIQUE student_no (or NOT NULL) rejected the row.
            db.rollback()
            flash(f"Student number {f['student_no']} already exists.", "error")
            return render_template("form.html", student=f, mode="add"), 400
        flash(f"Student {f['name']} was added.", "success")
        return redirect(url_for("index"))
    return render_template("form.html", student=None, mode="add")


# --- UPDATE: pre-fill the form, then UPDATE ... WHERE id=? (slide 10) -------
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    db = get_db()
    if request.method == "POST":
        f = request.form
        db.execute(
            "UPDATE students SET name=?, major=?, cohort=? WHERE id=?",
            (f["name"].strip(), f["major"].strip(), int(f["cohort"]), id),
        )
        db.commit()
        flash(f"Student {f['name']} was updated.", "success")
        return redirect(url_for("index"))

    student = db.execute(
        "SELECT * FROM students WHERE id=?", (id,)
    ).fetchone()
    if student is None:
        flash("Student not found.", "error")
        return redirect(url_for("index"))
    return render_template("form.html", student=student, mode="edit")


# --- DELETE: POST only, so opening a link never deletes a row (slide 8) -----
@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    db = get_db()
    student = db.execute(
        "SELECT * FROM students WHERE id=?", (id,)
    ).fetchone()
    if student is None:
        flash("Student not found.", "error")
        return redirect(url_for("index"))
    db.execute("DELETE FROM students WHERE id=?", (id,))
    db.commit()
    flash(f"Student {student['name']} was deleted.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
