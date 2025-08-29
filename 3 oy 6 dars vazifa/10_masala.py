import json

try:
    with open("users1.json", "r") as f:
        users=json.load(f)

    kattalar=list(filter(lambda x: x.get("age",0)>18,users))

    print("18 dan katta foydalanuvchilar:")
    for user in kattalar:
        print(user)

except Exception:
    print("xato")
