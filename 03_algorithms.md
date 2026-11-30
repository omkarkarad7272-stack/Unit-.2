# 3. Algorithms

**Add student** — Read details → build profile (validate marks 0–100, attendance 0–100, equal list lengths, e-mail format) → if roll already a key in the dict, report duplicate and stop → store profile under the roll key → add department to the departments set and subjects to the subjects set.

**Search by roll number** — Read roll → look up in dict → if found, display the profile; else "Student not found".

**Update** — Read roll and field → if roll missing, error → if field is name/department/email/phone/address/marks, validate the new value and replace it → else report "field cannot be updated".

**Delete** — Read roll → if missing, error → otherwise pop the record from the dict and confirm.

**Calculate average marks** — `total = sum(marks)`; `average = total / len(marks)`; class average = mean of all student averages (0 when the database is empty).

**Find highest scorer** — If the dict is empty return None; otherwise return the profile whose average is maximum.

**List students by department** — Normalise the input to upper-case → collect profiles whose department equals it → sort by name → display (or "No records").

**Count students** — Return the number of keys in the dict; per-department counts use a dict accumulator `counts[dept] = counts.get(dept, 0) + 1`.

**Generate reports (summary)** — Print total count, sorted departments set, per-department counts, and for each club the set of member names.
