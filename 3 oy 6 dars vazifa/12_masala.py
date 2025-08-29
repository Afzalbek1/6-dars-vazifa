import json

try:
    with open("students.json", "r") as f:
        students=json.load(f)

    best_students=list(filter(lambda x: x.get("GPA",0)>3.0,students))

    print("GPA > 3.0 bolgan studentlar:")
    for student in best_students:
        print(student)

except Exception as e:
    print("xato:", e)
