# 6. Testing Report

Automated: `python -m unittest discover -s tests -v` → **16 tests, all passing**. Manual: scripted console sessions (see `screenshots/`).

| ID | Category | Test | Expected | Result |
|----|----------|------|----------|--------|
| T1 | Manual | Add student with valid data | Added; department/subject sets updated | Pass |
| T2 | Duplicate | Add roll `101` twice | "Duplicate record" error; count unchanged (4) | Pass |
| T3 | Invalid input | Marks -1 and 101 | `ValueError` | Pass |
| T4 | Boundary | Marks 0 and 100 | Accepted | Pass |
| T5 | Invalid input | Marks/attendance list length mismatch | `ValueError` | Pass |
| T6 | Invalid input | E-mail `a@b`, `a@@b.com`, `@b.com`, `a@.com`, `a@b.`, empty | Rejected | Pass |
| T7 | Empty record | Blank/whitespace name | `ValueError` | Pass |
| T8 | Empty database | Highest scorer / class average / table | `None` / `0.0` / "No records available" | Pass |
| T9 | Search | Existing `102`; missing `999` | Diya Joshi; `None` / "not found" | Pass |
| T10 | Update | Marks to 60,70,80 | Average 70.0 | Pass |
| T11 | Update | Missing roll; marks 101; bad e-mail; field `salary` | Appropriate errors | Pass |
| T12 | Delete | Delete `104`, then again | Count 3; second delete errors | Pass |
| T13 | Logic | Highest scorer in sample data | Aarav Patil (91.67) | Pass |
| T14 | Logic | Class average | (91.67+45+75.33+63.67)/4 = 68.92 | Pass |
| T15 | Department | `" cse "` (case/space) and `civil` | Two CSE students sorted by name; empty list | Pass |
| T16 | Sets | Departments and club members | `{CSE, IT, MECH}`; Coding Club = Aarav, Sneha | Pass |
| T17 | Boundary | Grades at 90/89.99/80/70/60/50/49.99 | A+/A/A/B/C/D/F | Pass |
| T18 | Immutability | Assign to `profile["id"][0]` | `TypeError` | Pass |
| T19 | Manual | DOB `2007-1-x`, non-numeric marks, invalid menu | Friendly error; program continues | Pass |

## Dry run (class average)
Aarav: (88+92+95)/3 = 91.67 · Diya: (45+52+38)/3 = 45.00 · Sneha: (76+81+69)/3 = 75.33 · Rohan: (62+58+71)/3 = 63.67 → sum 275.67 → ÷ 4 = **68.92**.

## Debugging notes
Typical problems this design guards against: invalid dates crashing `int()` conversion (now a clear message), unordered set output (sorted before printing), and tuples being modified (they raise `TypeError`). *Add any additional bugs you personally fixed.*
