import json

try:
    with open("product.json","r") as f:
        data = json.load(f)

    price = data.get("price")

    if not isinstance(price,(int,float)):
        raise TypeError("price son bolishi kerak")
    print("Narx:",price)

except FileNotFoundError:
    print("Fayl topilmadi.")

except TypeError as e:
    print("xato", e)
