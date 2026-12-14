"""
Create instance/campus.db and the students table without the Flask shell.

    python init_db.py

Equivalent to:
    flask --app app shell
    >>> init_db()
"""

from app import app, init_db

if __name__ == "__main__":
    with app.app_context():
        init_db()
    print("Database initialized:", app.instance_path)
