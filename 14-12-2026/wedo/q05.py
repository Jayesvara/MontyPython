courses = {
    "Python": 2500,
    "SQL": 1800,
    "C++": 2200
}
print("All courses and fees:")
for course, fee in courses.items():
    print("{course}: {fee}")

print("\nCourse names:", list(courses.keys()))
print("Course fees:", list(courses.values()))

java_fee = courses.get("Java", "Not offered")
print("\nJava lookup:", java_fee)

courses.update({"Python": 2700, "Git": 1200})

removed_sql_fee = courses.pop("SQL")
print("\nRemoved SQL fee:", removed_sql_fee)

del courses["C++"]

print("\nFinal courses and fees:")
for course, fee in courses.items():
    print(f"{course}: {fee}")