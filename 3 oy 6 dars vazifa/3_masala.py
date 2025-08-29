import json

try: 
  with open("users.json", "r") as f: 
    data=json.load(f)
    selected=data[:5] 
    print(selected) 
except Exception as e: 
  print("xato",e)