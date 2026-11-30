# 2. Data Structure Selection Report

| Requirement | Structure | Reason |
|-------------|-----------|--------|
| Fast lookup of a student by roll number | `dict` keyed by roll | Average O(1) lookup, insert and delete; duplicate keys impossible |
| Complete student profile with named fields | `dict` | Readable access (`rec["name"]`), nested dict for contact info |
| Subjects, marks, attendance | `list` | Ordered; position `i` of each list refers to the same subject; mutable for updates |
| Roll no., registration no., date of birth | `tuple` | Identity data must not change accidentally; hashable |
| List of departments | `set` | Only unique values; `add()` is idempotent |
| Set of subjects offered | `set` | Unique values, `update()` merges new subjects |
| Student clubs | `set` | A student cannot join a club twice; `&`, `|`, `-` give common/either/only members |
| Names, e-mails, addresses | `str` | Text; `strip`, `title`, `split`, `count` for cleaning and validation |
| Sorting students for display | `sorted()` on a list built from `dict.values()` | Dictionaries are not ordered by roll, so sort explicitly |

## How they complement each other
The **dict** is the database; each value is a **dict** profile whose fields are **str**, **list**, **tuple** and **set**. Sets keep the global departments/subjects unique; lists keep ordered marks; the tuple protects identity data. Derived results (club members, department counts) are built by looping the dict and using `setdefault` / `get`.

## Trade-offs
- Parallel lists are simple but rely on equal length — validated in `make_profile`.
- Sets have no order, so they are `sorted()` before display.
- Data is still only in memory; permanent storage arrives in Unit 3.
