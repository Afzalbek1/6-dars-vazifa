import json

try:
    with open("user.json", "r") as f:
        data=json.load(f)

    email=data.get("email")

    if "@" not in email:
        raise ValueError("email notogri")

    print("Email togri:",email)

except FileNotFoundError:
    print("Fayl topilmadi.")
except json.JSONDecodeError:
    print("JSON faylda xato bor)")
except ValueError as e:
    print("email xato", e)

