"""String programming exercises: names, departments, addresses, e-mail IDs."""

name = "  aarav  PATIL "
print("Cleaned name   :", " ".join(name.split()).title())

dept = "computer science and engineering"
print("Department code:", "".join(w[0] for w in dept.upper().split() if w != "AND"))

address = "Plot 12, N-4 Road, Aurangabad, Maharashtra"
parts = [p.strip() for p in address.split(",")]
print("Address parts  :", parts, "| city:", parts[-2])

email = "Aarav.Patil@Example.com"
user, domain = email.lower().split("@")
print("E-mail user    :", user, "| domain:", domain)
print("Valid e-mail   :", email.count("@") == 1 and "." in domain)
print("Initials       :", "".join(w[0] for w in "aarav ganesh patil".title().split()))
print("Reversed name  :", "Aarav"[::-1])
