import json

try:
    with open("phones.json", "r") as f:
        phones=json.load(f)

    uzb_numbers=list(filter(lambda x: isinstance(x, str) and x.startswith("+998"),phones))

    print("+998 bilan boshlangan raqamlar:")
    for num in uzb_numbers:
        print(num)

except Exception as e:
    print("xato:", e)
