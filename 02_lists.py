"""List management: subjects, marks, attendance."""

subjects = ["Mathematics", "Physics", "Programming"]
marks = [88, 92, 95]
attendance = [92, 90, 96]

subjects.append("English"); marks.append(79); attendance.append(85)
print("After append   :", list(zip(subjects, marks)))

marks[3] = 84                      # update
print("After update   :", marks)

removed = subjects.pop(); marks.pop(); attendance.pop()
print("Removed subject:", removed)

print("Total / Average:", sum(marks), round(sum(marks) / len(marks), 2))
print("Highest / Lowest:", max(marks), min(marks))
print("Sorted marks   :", sorted(marks, reverse=True))
best = subjects[marks.index(max(marks))]
print("Best subject   :", best)
print("Low attendance :", [s for s, a in zip(subjects, attendance) if a < 91])
