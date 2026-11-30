"""
Student Record and Academic Management System - Unit 2
Data Organization using Python Collections

Collections used
  str   : names, departments, addresses, e-mail IDs
  list  : subjects, marks, attendance
  tuple : (roll number, registration number, date of birth) - immutable identity
  set   : departments, subjects, student clubs (unique values)
  dict  : the complete student profile, and the database keyed by roll number
"""

MAX_MARKS = 100


# ---------------------------------------------------------------- helpers
def valid_email(email):
    """Very simple e-mail check: one '@' with text on both sides and a dot after it."""
    if email.count("@") != 1:
        return False
    local, domain = email.split("@")
    return bool(local) and "." in domain and not domain.startswith(".") and not domain.endswith(".")


def calculate_grade(avg):
    for limit, grade in ((90, "A+"), (80, "A"), (70, "B"), (60, "C"), (50, "D")):
        if avg >= limit:
            return grade
    return "F"


def average(values):
    return sum(values) / len(values) if values else 0.0


# ---------------------------------------------------------------- core operations
def make_profile(roll, reg_no, dob, name, department, subjects, marks,
                 attendance, email, address, phone, clubs=()):
    """Build one complete student profile (a dictionary) after validating it."""
    if not roll or not name.strip():
        raise ValueError("Roll number and name are required.")
    if len(subjects) != len(marks) or len(subjects) != len(attendance):
        raise ValueError("Subjects, marks and attendance must have equal length.")
    if len(set(subjects)) != len(subjects):
        raise ValueError("Duplicate subjects are not allowed.")
    for m in marks:
        if not 0 <= m <= MAX_MARKS:
            raise ValueError(f"Marks must be between 0 and {MAX_MARKS}.")
    for a in attendance:
        if not 0 <= a <= 100:
            raise ValueError("Attendance must be between 0 and 100.")
    if not valid_email(email):
        raise ValueError("Invalid e-mail ID.")
    return {
        "id": (roll, reg_no, tuple(dob)),   # tuple: (roll, registration no, (yyyy, mm, dd))
        "name": name.strip().title(),
        "department": department.strip().upper(),
        "subjects": list(subjects),
        "marks": list(marks),
        "attendance": list(attendance),
        "contact": {"email": email.strip().lower(), "phone": phone, "address": address.strip()},
        "clubs": set(clubs),
    }


def add_student(db, profile, departments, all_subjects):
    roll = profile["id"][0]
    if roll in db:
        raise KeyError(f"Duplicate record: roll number {roll} already exists.")
    db[roll] = profile
    departments.add(profile["department"])      # sets keep only unique values
    all_subjects.update(profile["subjects"])


def search_student(db, roll):
    return db.get(roll)


def update_student(db, roll, field, value):
    if roll not in db:
        raise KeyError(f"No record for roll number {roll}.")
    rec = db[roll]
    if field in ("name", "department"):
        rec[field] = value.strip().title() if field == "name" else value.strip().upper()
    elif field in ("email", "phone", "address"):
        if field == "email" and not valid_email(value):
            raise ValueError("Invalid e-mail ID.")
        rec["contact"][field] = value
    elif field == "marks":                        # value = list of new marks
        if len(value) != len(rec["subjects"]) or any(not 0 <= m <= MAX_MARKS for m in value):
            raise ValueError("Marks must match the subject count and lie in 0-100.")
        rec["marks"] = list(value)
    else:
        raise ValueError(f"Field '{field}' cannot be updated.")


def delete_student(db, roll):
    if roll not in db:
        raise KeyError(f"No record for roll number {roll}.")
    return db.pop(roll)


def student_average(rec):
    return average(rec["marks"])


def highest_scorer(db):
    if not db:
        return None
    return max(db.values(), key=student_average)


def class_average(db):
    return average([student_average(r) for r in db.values()])


def by_department(db, department):
    dept = department.strip().upper()
    return sorted((r for r in db.values() if r["department"] == dept),
                  key=lambda r: r["name"])


def count_students(db):
    return len(db)


def department_counts(db):
    counts = {}
    for rec in db.values():
        counts[rec["department"]] = counts.get(rec["department"], 0) + 1
    return counts


def club_members(db):
    """Map each club to the set of student names in it."""
    result = {}
    for rec in db.values():
        for club in rec["clubs"]:
            result.setdefault(club, set()).add(rec["name"])
    return result


# ---------------------------------------------------------------- display
def format_profile(rec):
    roll, reg, dob = rec["id"]
    avg = student_average(rec)
    lines = [f"  Roll No / Reg No : {roll} / {reg}",
             f"  Name             : {rec['name']}",
             f"  Date of birth    : {dob[2]:02d}-{dob[1]:02d}-{dob[0]}",
             f"  Department       : {rec['department']}"]
    for s, m, a in zip(rec["subjects"], rec["marks"], rec["attendance"]):
        lines.append(f"  {s:<17}: marks {m:>5.1f} | attendance {a:>5.1f}%")
    lines += [f"  Average / Grade  : {avg:.2f} / {calculate_grade(avg)}",
              f"  E-mail           : {rec['contact']['email']}",
              f"  Phone            : {rec['contact']['phone']}",
              f"  Address          : {rec['contact']['address']}",
              f"  Clubs            : {', '.join(sorted(rec['clubs'])) or 'None'}"]
    return "\n".join(lines)


def format_table(records):
    if not records:
        return "  No records available."
    rows = [f"{'Roll':<7}{'Name':<18}{'Dept':<7}{'Avg':>7}  Grade", "-" * 46]
    for r in records:
        a = student_average(r)
        rows.append(f"{r['id'][0]:<7}{r['name']:<18}{r['department']:<7}{a:>7.2f}  {calculate_grade(a)}")
    return "\n".join(rows)


# ---------------------------------------------------------------- sample data
def sample_data():
    db, depts, subs = {}, set(), set()
    S = ["Mathematics", "Physics", "Programming"]
    rows = [
        ("101", "REG2026001", (2007, 5, 14), "aarav patil", "cse", [88, 92, 95], [92, 90, 96],
         "aarav@example.com", "Aurangabad", "9000000001", {"Coding Club", "Chess"}),
        ("102", "REG2026002", (2007, 8, 2), "diya joshi", "cse", [45, 52, 38], [70, 65, 72],
         "diya@example.com", "Pune", "9000000002", {"Drama"}),
        ("103", "REG2026003", (2006, 12, 21), "sneha kulkarni", "it", [76, 81, 69], [88, 85, 90],
         "sneha@example.com", "Nashik", "9000000003", {"Coding Club"}),
        ("104", "REG2026004", (2007, 3, 9), "rohan deshmukh", "mech", [62, 58, 71], [80, 78, 82],
         "rohan@example.com", "Jalna", "9000000004", set()),
    ]
    for r in rows:
        p = make_profile(r[0], r[1], r[2], r[3], r[4], S, r[5], r[6], r[7], r[8], r[9], r[10])
        add_student(db, p, depts, subs)
    return db, depts, subs


# ---------------------------------------------------------------- menu
def ask_float_list(subjects, label):
    values = []
    for s in subjects:
        while True:
            try:
                v = float(input(f"{label} in {s}: "))
                if 0 <= v <= 100:
                    values.append(v)
                    break
                print("  ! Must be between 0 and 100.")
            except ValueError:
                print("  ! Enter a valid number.")
    return values


def menu():
    print("\n===== Student Record Management System (Unit 2) =====")
    for line in ("1. Add student", "2. Search student", "3. Update student",
                 "4. Delete student", "5. Display all students", "6. Highest scorer & class average",
                 "7. List students by department", "8. Summary (counts, departments, clubs)", "9. Exit"):
        print(line)


def main(db=None, departments=None, all_subjects=None):
    if db is None:
        db, departments, all_subjects = {}, set(), set()
    default_subjects = ["Mathematics", "Physics", "Programming"]
    while True:
        menu()
        choice = input("Choice (1-9): ").strip()
        try:
            if choice == "1":
                roll = input("Roll number: ").strip()
                reg = input("Registration number: ").strip()
                try:
                    y, m, d = (int(x) for x in input("Date of birth (yyyy-mm-dd): ").split("-"))
                except ValueError:
                    raise ValueError("Date of birth must be in yyyy-mm-dd format.")
                name = input("Name: ")
                dept = input("Department: ")
                marks = ask_float_list(default_subjects, "Marks")
                att = ask_float_list(default_subjects, "Attendance %")
                email = input("E-mail: ")
                phone = input("Phone: ")
                address = input("Address: ")
                clubs = {c.strip().title() for c in input("Clubs (comma separated, blank for none): ").split(",") if c.strip()}
                p = make_profile(roll, reg, (y, m, d), name, dept, default_subjects, marks, att,
                                 email, phone=phone, address=address, clubs=clubs)
                add_student(db, p, departments, all_subjects)
                print("  Student added.")
            elif choice == "2":
                rec = search_student(db, input("Roll number: ").strip())
                print(format_profile(rec) if rec else "  Student not found.")
            elif choice == "3":
                roll = input("Roll number: ").strip()
                field = input("Field (name/department/email/phone/address/marks): ").strip().lower()
                if field == "marks":
                    value = ask_float_list(default_subjects, "New marks")
                else:
                    value = input("New value: ")
                update_student(db, roll, field, value)
                print("  Record updated.")
            elif choice == "4":
                rec = delete_student(db, input("Roll number: ").strip())
                print(f"  Deleted record of {rec['name']}.")
            elif choice == "5":
                print(format_table(sorted(db.values(), key=lambda r: r["id"][0])))
            elif choice == "6":
                top = highest_scorer(db)
                if top:
                    print(f"  Highest scorer: {top['name']} ({student_average(top):.2f})")
                    print(f"  Class average : {class_average(db):.2f}")
                else:
                    print("  No records available.")
            elif choice == "7":
                print(format_table(by_department(db, input("Department: "))))
            elif choice == "8":
                print(f"  Total students : {count_students(db)}")
                print(f"  Departments    : {', '.join(sorted(departments)) or 'None'}")
                print(f"  Per department : {dict(sorted(department_counts(db).items()))}")
                for club, members in sorted(club_members(db).items()):
                    print(f"  Club {club}: {', '.join(sorted(members))}")
            elif choice == "9":
                print("Goodbye!")
                break
            else:
                print("  ! Invalid choice.")
        except (ValueError, KeyError) as err:
            print(f"  ! {err.args[0] if err.args else err}")
    return db


if __name__ == "__main__":
    main()
