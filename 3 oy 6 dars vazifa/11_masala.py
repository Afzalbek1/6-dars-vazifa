import json

try:
    with open("numbers.json","r") as f:
        numbers=json.load(f)

    squares=list(map(lambda x: x**2,numbers))

    print("Sonlarning kvadrati:",squares)

except Exception:
    print("xato:")
