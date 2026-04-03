#Task C1 (tuple)
school_info = ("Astana IT University", "Astana", "2025-2026")
print("=" * 30)
print(school_info[0])
print(f"{school_info[1]} | {school_info[2]}")
print("=" * 30)

#Task C2 (list)
names = []
averages = []

while True:
    name = input("Enter student name (or 'done' to finish): ")
    if name == 'done':
        break
    try:
        m = float(input("Enter Math grade: "))
        ph = float(input("Enter Physics grade: "))
        p = float(input("Enter Python grade: "))

        average = (m + ph + p) / 3

        names.append(name)
        averages.append(round(average, 2))
        print()

    except ValueError:
        print("Please, enter grades by integer: ")

print("\n" + "-" * 30)
print(f"Student records ({len(names)} students): ")
print("-" * 30)

for i in range(len(names)):
    print(f"{names[i]} avg: {averages[i]:.2f}")

print("-" * 30 + "\n")

#Task C3 (set)
subjects = set()

while True:
    subject = input("Enter subject (or 'done' to finish): ")

    if subject == 'done':
        break

    subjects.add(subject)
    unique = list(set(subjects))

print(f"\nUnique subjects: {len(unique)}")
print(subjects)

#Task C4 (Class summary)
class_average = sum(averages) / len(averages)
top_student = averages.index(max(averages))
low_student = averages.index(min(averages))
summary = {
    "school": "Astana IT University",
    "total_students": len(names),
    "class_average": round(class_average, 2),
    "top_student": names[top_student],
    "top_student_score": averages[top_student],
    "lowest_student": names[low_student],
    "lowest_student_score": averages[low_student]
}

print("\n" + "=" * 30)
print("CLASS SUMMARY")
print(summary["school"])
print("=" * 30)

print(f"Total students : {summary['total_students']}")
print(f"Class average : {summary['class_average']}")
print("-" * 30)

for name, avg in zip(names, averages):
    print(f"{name} avg: {avg}")

print("-" * 30)
print(f"Top student : {summary['top_student']} ({summary["top_student_score"]})")
print(f"Lowest student : {summary['lowest_student']} ({summary["lowest_student_score"]})")
print("=" * 30)






