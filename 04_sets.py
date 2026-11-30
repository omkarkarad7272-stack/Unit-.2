"""Sets: departments, subjects, student clubs."""

departments = {"CSE", "IT", "MECH", "CSE", "IT"}   # duplicates removed
print("Departments    :", sorted(departments))

coding = {"Aarav", "Sneha", "Rohan"}
chess = {"Aarav", "Diya"}
print("Both clubs     :", sorted(coding & chess))
print("Either club    :", sorted(coding | chess))
print("Only coding    :", sorted(coding - chess))
print("Exactly one    :", sorted(coding ^ chess))
print("Subset test    :", {"Aarav"} <= coding)

subjects_cse = {"Maths", "Physics", "Programming"}
subjects_it = {"Maths", "Networks", "Programming"}
print("Common subjects:", sorted(subjects_cse & subjects_it))
print("All subjects   :", sorted(subjects_cse | subjects_it))
