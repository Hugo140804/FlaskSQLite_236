"""
Automated checks for every graded point (slide 13):
    40% CRUD works              -> test_crud_*
    20% parameterized queries   -> test_injection_*
    20% search feature          -> test_search_*
    20% code and UI quality     -> test_ui_*

Standard library only (unittest + Flask test client), no pip install.
Each test uses its own temporary SQLite file, so instance/campus.db is
not modified.

    python test_app.py
"""

import os
import sqlite3
import tempfile
import unittest

import app as app_module
from app import app

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA = os.path.join(HERE, "schema.sql")

NEW_STUDENT = {"student_no": "2361099", "name": "Dewi Anggraini",
               "major": "Informatika", "cohort": "2025"}


class StudentDataTest(unittest.TestCase):
    def setUp(self):
        fd, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        app_module.DATABASE = self.db_path      # get_db() reads this
        app.config.update(TESTING=True, SECRET_KEY="test")
        with app.app_context():
            with open(SCHEMA, encoding="utf8") as f:
                app_module.get_db().executescript(f.read())
            app_module.get_db().commit()
        self.client = app.test_client()

    def tearDown(self):
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def page(self, resp):
        return resp.get_data(as_text=True)

    def rows(self):
        con = sqlite3.connect(self.db_path)
        out = con.execute("SELECT student_no, name FROM students").fetchall()
        con.close()
        return out

    # --- Read ----------------------------------------------------------
    def test_read_index_lists_students_sorted_by_name(self):
        page = self.page(self.client.get("/"))
        self.assertLess(page.index("Andi Pratama"), page.index("Bunga Lestari"))
        self.assertLess(page.index("Bunga Lestari"), page.index("Citra Maharani"))
        self.assertIn("2361001", page)
        self.assertIn("2023", page)                       # cohort column

    def test_ui_has_search_edit_delete_and_css(self):
        page = self.page(self.client.get("/"))
        self.assertIn('name="q"', page)                   # search box
        self.assertIn("style.css", page)                  # base template
        self.assertIn("Edit", page)
        self.assertIn("Delete", page)
        self.assertIn("/static/", page)

    # --- Create --------------------------------------------------------
    def test_crud_add_student(self):
        resp = self.client.post("/add", data=NEW_STUDENT, follow_redirects=True)
        body = self.page(resp)
        self.assertEqual(resp.status_code, 200)
        self.assertIn("Dewi Anggraini", body)
        self.assertIn("was added", body)                  # flash()
        self.assertIn(("2361099", "Dewi Anggraini"), self.rows())

    def test_crud_add_rejects_duplicate_student_no(self):
        data = dict(NEW_STUDENT, student_no="2361001")    # already seeded
        resp = self.client.post("/add", data=data)
        self.assertEqual(resp.status_code, 400)
        self.assertIn("already exists", self.page(resp))
        self.assertEqual(len(self.rows()), 3)

    def test_crud_add_requires_student_no(self):
        resp = self.client.post("/add", data={"name": "X"})
        self.assertEqual(resp.status_code, 400)

    # --- Update --------------------------------------------------------
    def test_crud_edit_prefills_form(self):
        page = self.page(self.client.get("/edit/1"))
        self.assertIn('value="Andi Pratama"', page)
        self.assertIn('value="Informatika"', page)
        self.assertIn('value="2023"', page)

    def test_crud_edit_changes_row(self):
        resp = self.client.post(
            "/edit/1",
            data={"name": "Andi P.", "major": "Sistem Informasi", "cohort": "2022"},
            follow_redirects=True)
        body = self.page(resp)
        self.assertIn("Andi P.", body)
        self.assertIn("2022", body)
        self.assertIn("was updated", body)                # flash()
        self.assertNotIn("<td>Andi Pratama</td>", body)
        self.assertIn(("2361001", "Andi P."), self.rows())

    def test_crud_edit_missing_student_redirects(self):
        self.assertEqual(self.client.get("/edit/9999").status_code, 302)

    # --- Delete --------------------------------------------------------
    def test_crud_delete_removes_row(self):
        resp = self.client.post("/delete/1", follow_redirects=True)
        body = self.page(resp)
        self.assertNotIn("<td>Andi Pratama</td>", body)   # row is gone
        self.assertIn("was deleted", body)                # flash()
        self.assertEqual(len(self.rows()), 2)

    def test_crud_delete_requires_post(self):
        self.assertEqual(self.client.get("/delete/1").status_code, 405)

    # --- Search (Lab 03) -----------------------------------------------
    def test_search_partial_name(self):
        page = self.page(self.client.get("/?q=ung"))       # "Bunga"
        self.assertIn("Bunga Lestari", page)
        self.assertIn("matching", page)
        self.assertNotIn("Andi Pratama", page)

    def test_search_is_case_insensitive_for_ascii(self):
        page = self.page(self.client.get("/?q=CITRA"))
        self.assertIn("Citra Maharani", page)
        self.assertNotIn("Bunga Lestari", page)

    def test_search_no_match(self):
        self.assertIn("No students yet.", self.page(self.client.get("/?q=zzz")))

    # --- Parameterized queries (slide 11) ------------------------------
    def test_injection_in_search_returns_nothing(self):
        page = self.page(self.client.get("/?q=" + "' OR '1'='1"))
        self.assertIn("No students yet.", page)
        self.assertNotIn("Andi Pratama", page)

    def test_injection_in_student_no_is_stored_as_text(self):
        self.client.post("/add", data=dict(NEW_STUDENT, student_no="' OR '1'='1",
                                           name="Bobby Tables"))
        page = self.page(self.client.get("/"))
        self.assertIn("Bobby Tables", page)
        self.assertEqual(len(self.rows()), 4)             # exactly one new row


if __name__ == "__main__":
    unittest.main(verbosity=2)
