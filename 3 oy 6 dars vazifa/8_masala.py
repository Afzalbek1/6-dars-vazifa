import json

try:
    with open("user.json", "r") as f:
        data = json.load(f)
except Exception:
    print("Xatolik")
else:
    print("JSON malumotlari:", data)
