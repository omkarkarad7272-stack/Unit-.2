# 1. Problem Analysis

## Problem
The Unit 1 prototype kept each student's data in separate parallel lists. That is fragile (the lists can go out of step), cannot represent richer information (contact details, clubs, date of birth) and offers no update or delete.

## Information to be stored
Roll number · registration number · date of birth · name · department · subjects · marks · attendance · e-mail · phone · address · clubs

## Inputs and outputs
| Inputs | Outputs |
|--------|---------|
| Menu choice, student details, roll number to search/update/delete, department name | Confirmation / error messages, a student profile, record tables, highest scorer, class average, counts, club lists |

## Relationships between data
- One roll number → exactly one student profile (one-to-one, so a dictionary key).
- One student → many subjects, each with one mark and one attendance value (parallel ordered lists).
- Many students ↔ many clubs (a set per student; club → members is derived).
- Many students → one department (a set of unique departments is maintained).

## Functional requirements
Add, search, update, delete, display, average, highest scorer, list by department, count students.
