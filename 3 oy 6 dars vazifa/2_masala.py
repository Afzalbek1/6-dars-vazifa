import json

try:
  with open("data.json", "r") as f:  
    data =json.load(f)
    print(data)
except Exception as e: 
  print("Fayl mavjud emas",e)