import json

try:
    with open("numbers.json", "r") as f:
        numbers=json.load(f)

    juft_numbers=list(filter(lambda x: isinstance(x,int) and x % 2==0,numbers))
    print("Juft sonlar:",juft_numbers)

except Exception as e:
    print("xato:", e)
