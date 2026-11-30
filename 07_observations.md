# 7. Observations

1. A dictionary keyed by roll number removes the need for searching loops from Unit 1 — lookup is a single operation and duplicates are impossible by design.
2. Tuples are the right choice for identity values: they cannot be modified by accident and can be used as dictionary keys.
3. Sets make "unique departments" and "common club members" one-line operations (`add`, `&`, `|`, `-`).
4. Sets and dicts do not guarantee a display order that suits users, so output is sorted explicitly.
5. Separating logic functions from the menu (`main`) made the code testable without typing input.
6. Next step (Unit 3): store these records permanently in files and split the code into modules with exception handling.
