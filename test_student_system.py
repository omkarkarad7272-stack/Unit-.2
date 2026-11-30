import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import student_system as ss


def fresh():
    return ss.sample_data()


class TestValidation(unittest.TestCase):
    def test_valid_email(self):
        self.assertTrue(ss.valid_email("a@b.com"))
        for bad in ("", "a@b", "a@@b.com", "@b.com", "a@.com", "a@b."):
            self.assertFalse(ss.valid_email(bad), bad)

    def test_invalid_marks_rejected(self):
        for m in (-1, 101):
            with self.assertRaises(ValueError):
                ss.make_profile("1", "R", (2007, 1, 1), "x", "cse", ["a"], [m], [90], "a@b.com", "p", "a")

    def test_length_mismatch(self):
        with self.assertRaises(ValueError):
            ss.make_profile("1", "R", (2007, 1, 1), "x", "cse", ["a", "b"], [50], [90], "a@b.com", "p", "a")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            ss.make_profile("1", "R", (2007, 1, 1), "  ", "cse", ["a"], [50], [90], "a@b.com", "p", "a")

    def test_boundary_marks_accepted(self):
        p = ss.make_profile("1", "R", (2007, 1, 1), "x", "cse", ["a", "b"], [0, 100], [0, 100], "a@b.com", "p", "a")
        self.assertEqual(p["marks"], [0, 100])


class TestDatabase(unittest.TestCase):
    def test_count_and_sets(self):
        db, depts, subs = fresh()
        self.assertEqual(ss.count_students(db), 4)
        self.assertEqual(depts, {"CSE", "IT", "MECH"})
        self.assertEqual(subs, {"Mathematics", "Physics", "Programming"})

    def test_duplicate_record(self):
        db, d, s = fresh()
        dup = ss.make_profile("101", "R", (2007, 1, 1), "x", "cse", ["a"], [50], [90], "a@b.com", "p", "a")
        with self.assertRaises(KeyError):
            ss.add_student(db, dup, d, s)
        self.assertEqual(len(db), 4)

    def test_search(self):
        db, _, _ = fresh()
        self.assertEqual(ss.search_student(db, "102")["name"], "Diya Joshi")
        self.assertIsNone(ss.search_student(db, "999"))

    def test_update(self):
        db, _, _ = fresh()
        ss.update_student(db, "102", "marks", [60, 70, 80])
        self.assertAlmostEqual(ss.student_average(db["102"]), 70.0)
        ss.update_student(db, "102", "email", "new@x.org")
        self.assertEqual(db["102"]["contact"]["email"], "new@x.org")
        with self.assertRaises(KeyError):
            ss.update_student(db, "999", "name", "x")
        with self.assertRaises(ValueError):
            ss.update_student(db, "102", "marks", [101, 0, 0])
        with self.assertRaises(ValueError):
            ss.update_student(db, "102", "email", "bad")

    def test_delete(self):
        db, _, _ = fresh()
        ss.delete_student(db, "104")
        self.assertEqual(len(db), 3)
        with self.assertRaises(KeyError):
            ss.delete_student(db, "104")

    def test_highest_and_average(self):
        db, _, _ = fresh()
        self.assertEqual(ss.highest_scorer(db)["name"], "Aarav Patil")
        self.assertAlmostEqual(ss.class_average(db), (91.6667 + 45 + 75.3333 + 63.6667) / 4, places=2)

    def test_empty_database(self):
        self.assertIsNone(ss.highest_scorer({}))
        self.assertEqual(ss.class_average({}), 0.0)
        self.assertEqual(ss.format_table([]), "  No records available.")

    def test_by_department(self):
        db, _, _ = fresh()
        names = [r["name"] for r in ss.by_department(db, " cse ")]
        self.assertEqual(names, ["Aarav Patil", "Diya Joshi"])
        self.assertEqual(ss.by_department(db, "civil"), [])

    def test_department_counts_and_clubs(self):
        db, _, _ = fresh()
        self.assertEqual(ss.department_counts(db), {"CSE": 2, "IT": 1, "MECH": 1})
        self.assertEqual(ss.club_members(db)["Coding Club"], {"Aarav Patil", "Sneha Kulkarni"})

    def test_grade_boundaries(self):
        for avg, g in ((90, "A+"), (89.99, "A"), (80, "A"), (70, "B"), (60, "C"), (50, "D"), (49.99, "F")):
            self.assertEqual(ss.calculate_grade(avg), g)

    def test_tuple_identity_immutable(self):
        db, _, _ = fresh()
        with self.assertRaises(TypeError):
            db["101"]["id"][0] = "x"


if __name__ == "__main__":
    unittest.main()
