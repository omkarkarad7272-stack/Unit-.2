# 5. Pseudocode

```
PROCEDURE add_student(db, profile, departments, subjects)
    roll <- profile.id[0]
    IF roll IN db THEN RAISE duplicate error
    db[roll] <- profile
    ADD profile.department TO departments
    ADD ALL profile.subjects TO subjects

FUNCTION search_student(db, roll)
    RETURN db.get(roll)            // None when absent

PROCEDURE update_student(db, roll, field, value)
    IF roll NOT IN db THEN RAISE error
    IF field IN (name, department) THEN store formatted text
    ELSE IF field IN (email, phone, address) THEN validate email if needed; store in contact
    ELSE IF field = marks THEN
        IF LENGTH(value) != LENGTH(subjects) OR any mark outside 0..100 THEN RAISE error
        store marks
    ELSE RAISE error

PROCEDURE delete_student(db, roll)
    IF roll NOT IN db THEN RAISE error
    REMOVE db[roll]

FUNCTION average(values)
    IF values empty RETURN 0
    RETURN SUM(values) / LENGTH(values)

FUNCTION highest_scorer(db)
    IF db empty RETURN None
    best <- first student
    FOR EACH student IN db
        IF average(student.marks) > average(best.marks) THEN best <- student
    RETURN best

FUNCTION by_department(db, dept)
    dept <- UPPERCASE(TRIM(dept))
    result <- students WHERE student.department = dept
    RETURN result sorted by name

FUNCTION department_counts(db)
    counts <- empty dict
    FOR EACH student IN db: counts[dept] <- counts.get(dept, 0) + 1
    RETURN counts

FUNCTION club_members(db)
    result <- empty dict
    FOR EACH student IN db
        FOR EACH club IN student.clubs
            ADD student.name TO result[club]   // create empty set first if needed
    RETURN result
```
