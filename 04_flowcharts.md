# 4. Flowcharts

## Add Student
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll, reg no, DOB, name, dept, marks, attendance, contact, clubs/]
    B --> C{Valid? marks 0-100, attendance 0-100, e-mail ok, equal lengths}
    C -- No --> D[/Show error/] --> Z([End])
    C -- Yes --> E{Roll already in dict?}
    E -- Yes --> F[/Duplicate record error/] --> Z
    E -- No --> G[db roll = profile]
    G --> H[departments.add dept; subjects.update]
    H --> I[/Student added/] --> Z
```

## Search Student
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll/] --> C{roll in db?}
    C -- Yes --> D[/Display profile/] --> Z([End])
    C -- No --> E[/Student not found/] --> Z
```

## Update Record
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll, field, value/] --> C{roll in db?}
    C -- No --> E[/No record error/] --> Z([End])
    C -- Yes --> D{Field allowed?}
    D -- No --> F[/Field cannot be updated/] --> Z
    D -- Yes --> G{Value valid?}
    G -- No --> H[/Validation error/] --> Z
    G -- Yes --> I[Replace value] --> J[/Record updated/] --> Z
```

## Delete Record
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll/] --> C{roll in db?}
    C -- No --> D[/No record error/] --> Z([End])
    C -- Yes --> E[db.pop roll] --> F[/Deleted/] --> Z
```

## Display Records
```mermaid
flowchart TD
    A([Start]) --> B{db empty?}
    B -- Yes --> C[/No records available/] --> Z([End])
    B -- No --> D[Sort profiles by roll] --> E[For each: compute average and grade] --> F[/Print table row/] --> G{More?}
    G -- Yes --> E
    G -- No --> Z
```

## Calculate Average / Highest Scorer
```mermaid
flowchart TD
    A([Start]) --> B{db empty?}
    B -- Yes --> C[/No records/] --> Z([End])
    B -- No --> D[best = none; total = 0]
    D --> E[For each student: avg = sum marks / count]
    E --> F[total += avg; if avg > best avg then best = student]
    F --> G{More students?}
    G -- Yes --> E
    G -- No --> H[/Show best and total / count/] --> Z
```

## Generate Reports
```mermaid
flowchart TD
    A([Start]) --> B[count = len db]
    B --> C[Loop db: department counts via dict]
    C --> D[Loop db: club to set of names]
    D --> E[/Print count, departments, clubs/] --> Z([End])
```
