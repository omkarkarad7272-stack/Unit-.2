"""Tuples: immutable identity data - roll number, registration number, date of birth."""

student_id = ("101", "REG2026001", (2007, 5, 14))
roll, reg, dob = student_id        # unpacking
print("Roll / Reg     :", roll, reg)
print("Date of birth  : %02d-%02d-%d" % (dob[2], dob[1], dob[0]))

try:
    student_id[0] = "999"
except TypeError as e:
    print("Tuples are immutable ->", e)

ids = [("101", "R1"), ("102", "R2"), ("103", "R3")]
print("Sorted by roll :", sorted(ids, key=lambda t: t[0], reverse=True))
lookup = {student_id: "Aarav Patil"}   # tuples are hashable, so they can be dict keys
print("Tuple as key   :", lookup[("101", "REG2026001", (2007, 5, 14))])
