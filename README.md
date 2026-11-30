# Student Record and Academic Management System — Unit 2

**Data Organization using Python Collections**

A console application that stores, organizes, updates and retrieves student records using Python's built-in data structures — **strings, lists, tuples, sets and dictionaries** — integrated into one system.

- **Author:** Omkar Maruti Karad (Roll No=15)
- **Language:** Python 3.8+ (standard library only)

## Features
Add · Search by roll number · Update · Delete · Display all · Highest scorer · Class average · List by department · Count students · Department / club summary

## How each collection is used
| Collection | Used for |
|-----------|----------|
| `str` | Names, departments, addresses, e-mail IDs (cleaning, validation) |
| `list` | Subjects, marks, attendance (ordered, changeable) |
| `tuple` | Student identity `(roll, registration no., (yyyy, mm, dd))` — immutable |
| `set` | Departments, subjects, student clubs — unique values, set operations |
| `dict` | Complete student profile; the database is a dict keyed by roll number |

Example profile:
```python
{
  "id": ("101", "REG2026001", (2007, 5, 14)),
  "name": "Aarav Patil", "department": "CSE",
  "subjects": ["Mathematics", "Physics", "Programming"],
  "marks": [88, 92, 95], "attendance": [92, 90, 96],
  "contact": {"email": "aarav@example.com", "phone": "9000000001", "address": "Aurangabad"},
  "clubs": {"Coding Club", "Chess"},
}
```

## Run
```bash
python src/student_system.py          # interactive menu
python exercises/01_strings.py        # also 02_lists, 03_tuples, 04_sets
python -m unittest discover -s tests -v
```
The in-code `sample_data()` function provides four demo students used by the tests and screenshots.

## Repository structure
```
.
├── README.md
├── src/student_system.py            # integrated application
├── exercises/                       # string, list, tuple, set programs
├── tests/test_student_system.py     # 16 automated tests
├── docs/                            # analysis, data-structure report, algorithms, flowcharts,
│                                    # pseudocode, test report, observations
└── screenshots/                     # PNG screenshots + raw text output
```

## Screenshots
![Display and search](screenshots/01_display_search.png)
![Add, update, delete](screenshots/02_add_update_delete.png)
![Reports](screenshots/03_reports.png)
![Error handling](screenshots/04_error_handling.png)
![Collection exercises](screenshots/05_collection_exercises.png)
